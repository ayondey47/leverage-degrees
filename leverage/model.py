"""Operating, financial, and combined leverage.

* **DOL** (operating) = %ΔEBIT / %ΔSales = Contribution / EBIT
* **DFL** (financial) = %ΔEPS / %ΔEBIT = EBIT / (EBIT − Interest − Pref/(1−tax))
* **DCL** (combined)  = DOL × DFL = Contribution / (EBIT − Interest − Pref/(1−tax))

So a 1% change in sales moves EPS by **DCL%**. Higher fixed costs raise DOL;
more debt (interest) raises DFL.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class CostStructure:
    sales: float
    variable_costs: float
    fixed_costs: float
    interest: float = 0.0
    preferred_dividends: float = 0.0
    tax_rate: float = 0.0

    def __post_init__(self):
        if not 0.0 <= self.tax_rate < 1.0:
            raise ValueError("tax_rate must be in [0, 1)")
        if min(self.sales, self.variable_costs, self.fixed_costs) < 0:
            raise ValueError("sales/costs must be non-negative")

    @property
    def contribution_margin(self) -> float:
        return self.sales - self.variable_costs

    @property
    def ebit(self) -> float:
        return self.contribution_margin - self.fixed_costs

    @property
    def _pref_pretax(self) -> float:
        # Preferred dividends are paid after tax, so gross them up.
        return self.preferred_dividends / (1 - self.tax_rate) if self.preferred_dividends else 0.0

    @property
    def net_of_financing(self) -> float:
        return self.ebit - self.interest - self._pref_pretax


@dataclass
class LeverageResult:
    dol: float
    dfl: float
    dcl: float

    def predict_eps_change(self, sales_pct_change: float) -> float:
        """Predicted % change in EPS for a given % change in sales."""
        return self.dcl * sales_pct_change


def compute_leverage(cs: CostStructure) -> LeverageResult:
    if cs.ebit == 0:
        raise ValueError("EBIT is zero; DOL undefined")
    nof = cs.net_of_financing
    if nof == 0:
        raise ValueError("EBIT net of financing is zero; DFL undefined")
    dol = cs.contribution_margin / cs.ebit
    dfl = cs.ebit / nof
    return LeverageResult(dol=dol, dfl=dfl, dcl=dol * dfl)

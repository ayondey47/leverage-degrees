# Leverage Degrees

[![tests](https://github.com/ayondey47/leverage-degrees/actions/workflows/tests.yml/badge.svg)](https://github.com/ayondey47/leverage-degrees/actions/workflows/tests.yml)

The **degree of operating, financial, and combined leverage** (DOL / DFL / DCL) —
how a change in sales is amplified into EBIT and then into EPS. Pure stdlib.

```
DOL = %ΔEBIT / %ΔSales = Contribution / EBIT
DFL = %ΔEPS  / %ΔEBIT  = EBIT / (EBIT − Interest − Pref/(1−tax))
DCL = DOL × DFL        = Contribution / (EBIT − Interest − Pref/(1−tax))
```

A 1% change in sales moves EPS by **DCL%**. More fixed costs raise DOL; more debt
raises DFL.

## Use it

```bash
python cli.py --demo
python cli.py --sales 1000 --variable 400 --fixed 300 --interest 100 --sales-change 0.10
```

```python
from leverage import CostStructure, compute_leverage

cs = CostStructure(sales=1000, variable_costs=400, fixed_costs=300, interest=100)
r = compute_leverage(cs)
print(r.dol, r.dfl, r.dcl)              # 2.0 1.5 3.0
r.predict_eps_change(0.10)              # 0.30  (10% sales -> 30% EPS)
```

## Tests

```bash
pytest -q
```

Pin DOL/DFL/DCL on a worked example, the `DCL = DOL × DFL` identity, the EPS
prediction, no-leverage giving all 1.0, the sensitivities (more fixed costs raise
DOL, more interest raises DFL), and preferred dividends grossed up for tax.
Python 3.10 / 3.11 / 3.12. Stdlib only.

---

*Part of a corporate-finance portfolio by
[Ayon Dey](https://github.com/ayondey47). MIT licensed.*

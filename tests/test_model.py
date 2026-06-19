import pytest

from leverage import CostStructure, compute_leverage


def _cs(**ov):
    base = dict(sales=1000, variable_costs=400, fixed_costs=300, interest=100)
    base.update(ov)
    return CostStructure(**base)


def test_contribution_and_ebit():
    cs = _cs()
    assert cs.contribution_margin == 600
    assert cs.ebit == 300


def test_leverage_degrees():
    r = compute_leverage(_cs())
    assert r.dol == pytest.approx(600 / 300)        # 2.0
    assert r.dfl == pytest.approx(300 / 200)        # 1.5
    assert r.dcl == pytest.approx(3.0)


def test_dcl_is_dol_times_dfl():
    r = compute_leverage(_cs())
    assert r.dcl == pytest.approx(r.dol * r.dfl)


def test_predict_eps_change():
    r = compute_leverage(_cs())
    # 10% sales increase -> DCL * 10% = 30% EPS increase.
    assert r.predict_eps_change(0.10) == pytest.approx(0.30)


def test_no_leverage_all_ones():
    cs = CostStructure(sales=1000, variable_costs=400, fixed_costs=0, interest=0)
    r = compute_leverage(cs)
    assert r.dol == pytest.approx(1.0)
    assert r.dfl == pytest.approx(1.0)
    assert r.dcl == pytest.approx(1.0)


def test_more_fixed_costs_raise_dol():
    low = compute_leverage(_cs(fixed_costs=100)).dol
    high = compute_leverage(_cs(fixed_costs=400)).dol
    assert high > low


def test_more_interest_raises_dfl():
    low = compute_leverage(_cs(interest=50)).dfl
    high = compute_leverage(_cs(interest=200)).dfl
    assert high > low


def test_preferred_dividends_grossed_up():
    cs = _cs(preferred_dividends=30, tax_rate=0.25)
    # net of financing = 300 - 100 - 30/0.75 = 300 - 100 - 40 = 160
    r = compute_leverage(cs)
    assert r.dfl == pytest.approx(300 / 160)


def test_validation():
    with pytest.raises(ValueError):
        CostStructure(sales=1000, variable_costs=400, fixed_costs=300, tax_rate=1.0)
    with pytest.raises(ValueError):
        compute_leverage(CostStructure(sales=700, variable_costs=400, fixed_costs=300))  # EBIT 0

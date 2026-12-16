from app.rules import HELPERS


def _f():
    assert 'apply_refund_cap' in HELPERS, 'helper apply_refund_cap is not registered'
    return HELPERS['apply_refund_cap']['fn']


def test_apply_refund_cap_example_0():
    assert _f()(**{'item_paid_cents': 5000, 'already_refunded_cents': 0, 'requested_amount_cents': 6000}) == 5000

def test_apply_refund_cap_example_1():
    assert _f()(**{'item_paid_cents': 5000, 'already_refunded_cents': 1000, 'requested_amount_cents': 4500}) == 4000

def test_apply_refund_cap_example_2():
    assert _f()(**{'item_paid_cents': 5000, 'already_refunded_cents': 2000, 'requested_amount_cents': 2000}) == 2000


# --- examiner's edge cases ---
def test_refund_cap_under():
    # requested amount is below the allowable cap
    result = _f()(item_paid_cents=5000,
                  already_refunded_cents=1000,
                  requested_amount_cents=3000)
    assert result == 3000


def test_refund_cap_equal():
    # requested amount exactly matches the allowable cap
    result = _f()(item_paid_cents=5000,
                  already_refunded_cents=1000,
                  requested_amount_cents=4000)
    assert result == 4000


def test_refund_cap_over():
    # requested amount exceeds the allowable cap and should be reduced
    result = _f()(item_paid_cents=5000,
                  already_refunded_cents=1000,
                  requested_amount_cents=4500)
    assert result == 4000


def test_refund_cap_zero_paid():
    # nothing was paid; any requested amount must be capped at zero
    result = _f()(item_paid_cents=0,
                  already_refunded_cents=0,
                  requested_amount_cents=1234)
    assert result == 0


def test_refund_cap_already_fully_refunded():
    # already refunded equals the amount paid; no further refund possible
    result = _f()(item_paid_cents=5000,
                  already_refunded_cents=5000,
                  requested_amount_cents=1000)
    assert result == 0


def test_refund_cap_already_exceeds_paid():
    # already refunded exceeds amount paid; cap should not become negative
    result = _f()(item_paid_cents=4000,
                  already_refunded_cents=5000,
                  requested_amount_cents=2000)
    assert result == 0


def test_refund_cap_large_values():
    # large numbers, including the approval threshold boundary (25000 cents)
    result = _f()(item_paid_cents=30000,
                  already_refunded_cents=5000,
                  requested_amount_cents=26000)
    # cap is 25000; requested exceeds it, so result should be capped
    assert result == 25000


def test_refund_cap_requested_zero():
    # requested amount is zero; should return zero regardless of other values
    result = _f()(item_paid_cents=8000,
                  already_refunded_cents=2000,
                  requested_amount_cents=0)
    assert result == 0


def test_refund_cap_negative_requested():
    # negative requested amount should be returned unchanged (function does not enforce positivity)
    result = _f()(item_paid_cents=5000,
                  already_refunded_cents=1000,
                  requested_amount_cents=-500)
    assert result == -500

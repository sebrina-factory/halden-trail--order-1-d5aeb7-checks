from app.rules import HELPERS


def _f():
    assert 'requires_manual_approval' in HELPERS, 'helper requires_manual_approval is not registered'
    return HELPERS['requires_manual_approval']['fn']


def test_requires_manual_approval_example_0():
    assert _f()(**{'amount_cents': 24999}) == False

def test_requires_manual_approval_example_1():
    assert _f()(**{'amount_cents': 25000}) == False

def test_requires_manual_approval_example_2():
    assert _f()(**{'amount_cents': 25001}) == True

def test_requires_manual_approval_example_3():
    assert _f()(**{'amount_cents': 50000}) == True


# --- examiner's edge cases ---
def test_zero_amount():
    assert _f(amount_cents=0) is False


def test_one_cent_below_threshold():
    assert _f(amount_cents=24999) is False


def test_exact_threshold():
    assert _f(amount_cents=25000) is False


def test_one_cent_above_threshold():
    assert _f(amount_cents=25001) is True


def test_large_amount():
    assert _f(amount_cents=1_000_000) is True


def test_negative_amount():
    assert _f(amount_cents=-1) is False

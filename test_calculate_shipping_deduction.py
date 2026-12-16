from app.rules import HELPERS


def _f():
    assert 'calculate_shipping_deduction' in HELPERS, 'helper calculate_shipping_deduction is not registered'
    return HELPERS['calculate_shipping_deduction']['fn']


def test_calculate_shipping_deduction_example_0():
    assert _f()(**{'is_halden_error': True}) == 0

def test_calculate_shipping_deduction_example_1():
    assert _f()(**{'is_halden_error': False}) == 800


# --- examiner's edge cases ---
def test_calculate_shipping_deduction_halden_error_true():
    result = _f()(is_halden_error=True)
    assert result == 0


def test_calculate_shipping_deduction_halden_error_false():
    result = _f()(is_halden_error=False)
    assert result == 800

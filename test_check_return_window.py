from app.rules import HELPERS


def _f():
    assert 'check_return_window' in HELPERS, 'helper check_return_window is not registered'
    return HELPERS['check_return_window']['fn']


def test_check_return_window_example_0():
    assert _f()(**{'days_since_delivery': 15, 'is_defective': False, 'is_final_sale': False}) == 'full_refund'

def test_check_return_window_example_1():
    assert _f()(**{'days_since_delivery': 45, 'is_defective': False, 'is_final_sale': False}) == 'store_credit_or_exchange'

def test_check_return_window_example_2():
    assert _f()(**{'days_since_delivery': 70, 'is_defective': False, 'is_final_sale': False}) == 'no_return'

def test_check_return_window_example_3():
    assert _f()(**{'days_since_delivery': 10, 'is_defective': True, 'is_final_sale': False}) == 'replacement_or_refund'

def test_check_return_window_example_4():
    assert _f()(**{'days_since_delivery': 10, 'is_defective': False, 'is_final_sale': True}) == 'no_return'

def test_check_return_window_example_5():
    assert _f()(**{'days_since_delivery': 5, 'is_defective': True, 'is_final_sale': True}) == 'replacement_or_refund'

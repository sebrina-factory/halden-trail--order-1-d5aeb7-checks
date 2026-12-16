from app.rules import HELPERS


def _f():
    assert 'calculate_incomplete_deduction' in HELPERS, 'helper calculate_incomplete_deduction is not registered'
    return HELPERS['calculate_incomplete_deduction']['fn']


def test_calculate_incomplete_deduction_example_0():
    assert _f()(**{'item_value_cents': 10000, 'is_complete': True}) == 10000

def test_calculate_incomplete_deduction_example_1():
    assert _f()(**{'item_value_cents': 10000, 'is_complete': False}) == 8500

def test_calculate_incomplete_deduction_example_2():
    assert _f()(**{'item_value_cents': 2000, 'is_complete': False}) == 1700


# --- examiner's edge cases ---
def test_complete_returns_full_value():
    # When the return is complete, the value should be unchanged (including zero)
    assert _f()(item_value_cents=0, is_complete=True) == 0
    assert _f()(item_value_cents=12345, is_complete=True) == 12345


def test_incomplete_zero_value():
    # Zero value stays zero even after the 15 % deduction
    assert _f()(item_value_cents=0, is_complete=False) == 0


def test_incomplete_small_values_floor_behavior():
    # Values that would produce a fractional cent after 15 % deduction are floored
    # 1 ¢ → 0 ¢ (0.85 ¢ floored)
    assert _f()(item_value_cents=1, is_complete=False) == 0
    # 2 ¢ → 1 ¢ (1.70 ¢ floored)
    assert _f()(item_value_cents=2, is_complete=False) == 1
    # 3 ¢ → 2 ¢ (2.55 ¢ floored)
    assert _f()(item_value_cents=3, is_complete=False) == 2


def test_incomplete_exact_multiple_of_100():
    # Exact multiples of 100 cents give a clean 15 % deduction
    assert _f()(item_value_cents=100, is_complete=False) == 85
    assert _f()(item_value_cents=2000, is_complete=False) == 1700  # example from contract
    assert _f()(item_value_cents=10000, is_complete=False) == 8500


def test_incomplete_just_before_multiple():
    # 99 ¢ → 84 ¢ (99 * 85 // 100 = 84)
    assert _f()(item_value_cents=99, is_complete=False) == 84
    # 199 ¢ → 169 ¢
    assert _f()(item_value_cents=199, is_complete=False) == 169


def test_incomplete_just_after_multiple():
    # 101 ¢ → 85 ¢ (101 * 85 // 100 = 85)
    assert _f()(item_value_cents=101, is_complete=False) == 85
    # 201 ¢ → 170 ¢
    assert _f()(item_value_cents=201, is_complete=False) == 170


def test_incomplete_large_value_boundary():
    # Test a value just below the approval threshold (25 000 ¢) and just above it
    # The function itself does not enforce approval, it only applies the 15 % rule
    below = 24999
    above = 25001
    assert _f()(item_value_cents=below, is_complete=False) == below * 85 // 100
    assert _f()(item_value_cents=above, is_complete=False) == above * 85 // 100


def test_is_complete_true_ignores_deduction_at_high_value():
    # Even a very large amount should be returned unchanged when complete
    assert _f()(item_value_cents=999999, is_complete=True) == 999999

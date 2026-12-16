from app.rules import HELPERS


def _f():
    assert 'calculate_kit_part_refund' in HELPERS, 'helper calculate_kit_part_refund is not registered'
    return HELPERS['calculate_kit_part_refund']['fn']


def test_calculate_kit_part_refund_example_0():
    assert _f()(**{'kit_price_cents': 8000, 'part_list_price_cents': 5000, 'sum_list_prices_cents': 10000}) == 4000

def test_calculate_kit_part_refund_example_1():
    assert _f()(**{'kit_price_cents': 9000, 'part_list_price_cents': 3000, 'sum_list_prices_cents': 9000}) == 3000

def test_calculate_kit_part_refund_example_2():
    assert _f()(**{'kit_price_cents': 5000, 'part_list_price_cents': 2000, 'sum_list_prices_cents': 8000}) == 1250


# --- examiner's edge cases ---
def test_refund_example_1():
    assert calculate_kit_part_refund(
        kit_price_cents=8000,
        part_list_price_cents=5000,
        sum_list_prices_cents=10000,
    ) == 4000


def test_refund_example_2():
    assert calculate_kit_part_refund(
        kit_price_cents=9000,
        part_list_price_cents=3000,
        sum_list_prices_cents=9000,
    ) == 3000


def test_refund_example_3():
    assert calculate_kit_part_refund(
        kit_price_cents=5000,
        part_list_price_cents=2000,
        sum_list_prices_cents=8000,
    ) == 1250


def test_refund_zero_kit_price():
    assert calculate_kit_part_refund(
        kit_price_cents=0,
        part_list_price_cents=5000,
        sum_list_prices_cents=10000,
    ) == 0


def test_refund_zero_part_list_price():
    assert calculate_kit_part_refund(
        kit_price_cents=8000,
        part_list_price_cents=0,
        sum_list_prices_cents=10000,
    ) == 0


def test_refund_part_equals_sum():
    # part list price equals the sum of list prices → full kit price should be refunded
    assert calculate_kit_part_refund(
        kit_price_cents=7500,
        part_list_price_cents=10000,
        sum_list_prices_cents=10000,
    ) == 7500


def test_refund_part_one_less_than_sum():
    # tests rounding down (integer division) when the division is not exact
    assert calculate_kit_part_refund(
        kit_price_cents=1000,
        part_list_price_cents=999,
        sum_list_prices_cents=1000,
    ) == 999


def test_refund_part_greater_than_sum():
    # part list price larger than the sum – function should still compute the formula
    assert calculate_kit_part_refund(
        kit_price_cents=4000,
        part_list_price_cents=1500,
        sum_list_prices_cents=1000,
    ) == 6000


def test_refund_sum_list_prices_zero_raises():
    # division by zero should raise an exception (ZeroDivisionError)
    try:
        calculate_kit_part_refund(
            kit_price_cents=8000,
            part_list_price_cents=5000,
            sum_list_prices_cents=0,
        )
    except ZeroDivisionError:
        assert True
    else:
        assert False, "Expected ZeroDivisionError when sum_list_prices_cents is zero"


def test_refund_all_zeros():
    # all inputs zero – should return zero without error
    assert calculate_kit_part_refund(
        kit_price_cents=0,
        part_list_price_cents=0,
        sum_list_prices_cents=0,
    ) == 0

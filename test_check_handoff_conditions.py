from app.rules import HELPERS


def _f():
    assert 'check_handoff_conditions' in HELPERS, 'helper check_handoff_conditions is not registered'
    return HELPERS['check_handoff_conditions']['fn']


def test_check_handoff_conditions_example_0():
    assert _f()(**{'has_safety_incident': False, 'has_legal_threat': False, 'has_payment_dispute': False, 'recent_returns_count': 2}) == False

def test_check_handoff_conditions_example_1():
    assert _f()(**{'has_safety_incident': True, 'has_legal_threat': False, 'has_payment_dispute': False, 'recent_returns_count': 1}) == True

def test_check_handoff_conditions_example_2():
    assert _f()(**{'has_safety_incident': False, 'has_legal_threat': False, 'has_payment_dispute': False, 'recent_returns_count': 4}) == True

def test_check_handoff_conditions_example_3():
    assert _f()(**{'has_safety_incident': False, 'has_legal_threat': True, 'has_payment_dispute': False, 'recent_returns_count': 3}) == True


# --- examiner's edge cases ---
def test_handoff_no_flags_low_returns():
    # all flags false, returns count below threshold
    assert _f()(
        has_safety_incident=False,
        has_legal_threat=False,
        has_payment_dispute=False,
        recent_returns_count=2,
    ) is False


def test_handoff_safety_incident_triggers():
    # safety incident alone should trigger handoff
    assert _f()(
        has_safety_incident=True,
        has_legal_threat=False,
        has_payment_dispute=False,
        recent_returns_count=0,
    ) is True


def test_handoff_legal_threat_triggers():
    # legal threat alone should trigger handoff
    assert _f()(
        has_safety_incident=False,
        has_legal_threat=True,
        has_payment_dispute=False,
        recent_returns_count=0,
    ) is True


def test_handoff_payment_dispute_triggers():
    # payment dispute alone should trigger handoff
    assert _f()(
        has_safety_incident=False,
        has_legal_threat=False,
        has_payment_dispute=True,
        recent_returns_count=0,
    ) is True


def test_handoff_returns_exact_limit_no_trigger():
    # exactly the max allowed returns (3) should NOT trigger handoff
    assert _f()(
        has_safety_incident=False,
        has_legal_threat=False,
        has_payment_dispute=False,
        recent_returns_count=3,
    ) is False


def test_handoff_returns_just_above_limit_triggers():
    # one more than the limit (4) should trigger handoff
    assert _f()(
        has_safety_incident=False,
        has_legal_threat=False,
        has_payment_dispute=False,
        recent_returns_count=4,
    ) is True


def test_handoff_multiple_flags_all_true():
    # any combination of true flags must still return True
    assert _f()(
        has_safety_incident=True,
        has_legal_threat=True,
        has_payment_dispute=True,
        recent_returns_count=5,
    ) is True


def test_handoff_negative_returns_count():
    # negative return count is below the threshold, should not trigger
    assert _f()(
        has_safety_incident=False,
        has_legal_threat=False,
        has_payment_dispute=False,
        recent_returns_count=-1,
    ) is False


def test_handoff_zero_returns_no_flags():
    # zero returns and no flags should not trigger handoff
    assert _f()(
        has_safety_incident=False,
        has_legal_threat=False,
        has_payment_dispute=False,
        recent_returns_count=0,
    ) is False


def test_handoff_flag_true_with_high_returns():
    # flag true overrides count; still True even if count is high
    assert _f()(
        has_safety_incident=True,
        has_legal_threat=False,
        has_payment_dispute=False,
        recent_returns_count=10,
    ) is True

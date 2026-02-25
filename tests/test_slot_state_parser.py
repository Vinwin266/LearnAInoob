from voice_agent.llm_learning import DEFAULT_SLOT_STATE, update_slote_state, update_slot_state


def test_update_slot_state_extracts_all_slots() -> None:
    state = DEFAULT_SLOT_STATE.copy()
    text = "city is Bangalore budget is 1200000 transmission is automatic fuel is petrol"

    updated = update_slot_state(state, text)

    assert updated["city"] == "Bangalore"
    assert updated["budget_max"] == "1200000"
    assert updated["transmission"] == "automatic"
    assert updated["fuel"] == "petrol"


def test_update_slot_state_handles_case_and_punctuation() -> None:
    state = DEFAULT_SLOT_STATE.copy()
    text = "City is New York, budget max is $40,000. Fuel is Hybrid!"

    update_slot_state(state, text)

    assert state["city"] == "New York"
    assert state["budget_max"] == "$40,000"
    assert state["fuel"] == "hybrid"
    assert state["transmission"] is None


def test_update_slot_state_leaves_unknown_text_unchanged() -> None:
    state = DEFAULT_SLOT_STATE.copy()
    state["city"] = "Delhi"

    update_slot_state(state, "show me best cars for long drive")

    assert state["city"] == "Delhi"
    assert state["budget_max"] is None
    assert state["transmission"] is None
    assert state["fuel"] is None


def test_update_slote_state_alias_is_supported() -> None:
    state = DEFAULT_SLOT_STATE.copy()

    update_slote_state(state, "transmission is manual")

    assert state["transmission"] == "manual"


def test_city_and_budget_from_under_amount_in_city() -> None:
    state = DEFAULT_SLOT_STATE.copy()

    update_slot_state(state, "Need a car under 8L in Gurgaon")

    assert state["budget_max"] == "8L"
    assert state["city"] == "Gurgaon"


def test_budget_from_below_and_amount_budget_patterns() -> None:
    state_below = DEFAULT_SLOT_STATE.copy()
    update_slot_state(state_below, "Looking below 12 lakh")
    assert state_below["budget_max"] == "12 lakh"

    state_amount_budget = DEFAULT_SLOT_STATE.copy()
    update_slot_state(state_amount_budget, "Need a 10L budget family car")
    assert state_amount_budget["budget_max"] == "10L"


def test_transmission_short_forms() -> None:
    state_at = DEFAULT_SLOT_STATE.copy()
    update_slot_state(state_at, "I prefer AT car")
    assert state_at["transmission"] == "automatic"

    state_mt = DEFAULT_SLOT_STATE.copy()
    update_slot_state(state_mt, "I prefer MT")
    assert state_mt["transmission"] == "manual"


def test_fuel_keywords() -> None:
    state_ev = DEFAULT_SLOT_STATE.copy()
    update_slot_state(state_ev, "I want an EV")
    assert state_ev["fuel"] == "electric"

    state_electric = DEFAULT_SLOT_STATE.copy()
    update_slot_state(state_electric, "I want electric car")
    assert state_electric["fuel"] == "electric"

    state_diesel = DEFAULT_SLOT_STATE.copy()
    update_slot_state(state_diesel, "diesel preferred")
    assert state_diesel["fuel"] == "diesel"

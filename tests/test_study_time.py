from src.study_time import calculate_weekly_hours


def test_converts_string_inputs():
    assert calculate_weekly_hours("45", "4") == 3.0


def test_rounds_to_two_decimals():
    assert calculate_weekly_hours("35", "5") == 2.92

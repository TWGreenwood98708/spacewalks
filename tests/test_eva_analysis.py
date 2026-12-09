import pytest
import pytest_cov
from eva_data_analysis import text_to_duration, calculate_crew_size

def test_text_to_duration_float():
    actual_result = text_to_duration("10:20") 
    expected_result = 10.333_333_333
    assert actual_result == pytest.approx(expected_result)
def test_text_to_duration_int():
    actual_result =  text_to_duration("10:00")
    expected_result = 10
    assert actual_result == expected_result
    

@pytest.mark.parametrize("input_value, expected_result", [
    ("name1;", 1),
    ("name1; name2;", 2),
    ("", None)
])

def test_calculate_crew_size(input_value, expected_result):
    """
    Test that calculate_crew_size returns expected ground truth values
    for typical crew values
    """
    actual_result = calculate_crew_size(input_value)
    assert actual_result == expected_result
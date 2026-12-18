
from main import calculate_result


def test_student_pass():
    result = calculate_result("Mahek", [80, 70, 90])

    assert result["name"] == "Mahek"
    assert result["total"] == 240
    assert result["percentage"] == 80
    assert result["result"] == "PASS"


def test_student_fail():
    result = calculate_result("Rahul", [20, 30, 25])

    assert result["total"] == 75
    assert result["percentage"] == 25
    assert result["result"] == "FAIL"


def test_student_with_full_marks():
    result = calculate_result("Amit", [100, 100, 100])

    assert result["percentage"] == 100
    assert result["result"] == "PASS"

from grade import calculate_grade


def test_grade_a():
    assert calculate_grade(95) == "A"


def test_grade_fail():
    assert calculate_grade(25) == "Fail"


def test_grade_invalid():
    assert calculate_grade(120) == "Invalid Marks"


def test_grade_boundary():
    assert calculate_grade(40) == "D"

def test_division(task):
    assert task.divide("4 2") == 2.0


def test_multiple_spaces(task):
    assert task.divide("9    3") == 3.0


def test_division_by_zero(task):
    assert task.divide("4 0") == "Error code: division by zero"


def test_invalid_literal(task):
    assert task.divide("* 1") == "Error code: invalid literal for int() with base 10: '*'"

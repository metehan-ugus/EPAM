import pytest


@pytest.mark.parametrize("a, b, expected", [
    (1, 1, 18.5),
    (2, 0, 8.0),
    (0, 1, 25.0),
    (2, 1, 9.8),
    (3, 1, 6.1),
    (1, 2, 31.0),
])
def test_exact_values(task, a, b, expected):
    assert task.some_expression_with_rounding(a, b) == pytest.approx(expected)


def test_result_has_two_decimal_places(task):
    result = task.some_expression_with_rounding(2, 2)
    assert abs(result - 74 / 17) <= 0.01
    assert result == round(result, 2)

import pytest

VALID = "Pixel created!"
INVALID = "Function call is not valid!"


def test_readme_examples(task):
    assert task.set_pixel(0, 127, 300) == INVALID
    assert task.set_pixel(0, 127, 250) == VALID


@pytest.mark.parametrize("args", [(0, 0, 0), (256, 256, 256)])
def test_bounds_inclusive(task, args):
    assert task.set_pixel(*args) == VALID


@pytest.mark.parametrize("args", [(-1, 0, 0), (0, 257, 0), (0, 0, -5)])
def test_out_of_range(task, args):
    assert task.set_pixel(*args) == INVALID


def test_uses_wraps(task):
    assert task.set_pixel.__name__ == 'set_pixel'

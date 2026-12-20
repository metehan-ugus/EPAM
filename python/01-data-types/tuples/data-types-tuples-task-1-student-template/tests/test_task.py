def test_readme_example(task):
    assert task.get_tuple(87178291199) == (8, 7, 1, 7, 8, 2, 9, 1, 1, 9, 9)


def test_single_digit(task):
    assert task.get_tuple(5) == (5,)


def test_with_zeros(task):
    assert task.get_tuple(1000) == (1, 0, 0, 0)

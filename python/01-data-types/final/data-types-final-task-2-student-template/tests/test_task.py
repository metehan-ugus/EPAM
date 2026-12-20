def test_readme_example(task):
    assert task.check(2, 4, 3, 7) == [[6, 8, 10, 12, 14], [9, 12, 15, 18, 21], [12, 16, 20, 24, 28]]


def test_single_cell(task):
    assert task.check(5, 5, 6, 6) == [[30]]


def test_single_row(task):
    assert task.check(1, 1, 1, 4) == [[1, 2, 3, 4]]

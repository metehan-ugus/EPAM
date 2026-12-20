def test_readme_example(task):
    assert task.generate_squares(5) == {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}


def test_one(task):
    assert task.generate_squares(1) == {1: 1}

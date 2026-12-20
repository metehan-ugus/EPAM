def test_readme_example_1(task):
    assert task.foo([1, 2, 3, 4, 5]) == [120, 60, 40, 30, 24]


def test_readme_example_2(task):
    assert task.foo([3, 2, 1]) == [2, 3, 6]


def test_with_one_zero(task):
    assert task.foo([0, 2, 3]) == [6, 0, 0]


def test_with_two_zeros(task):
    assert task.foo([0, 2, 0]) == [0, 0, 0]


def test_negative_numbers(task):
    assert task.foo([-1, 2, -3]) == [-6, 3, -2]


def test_does_not_modify_input(task):
    nums = [1, 2, 3]
    task.foo(nums)
    assert nums == [1, 2, 3]

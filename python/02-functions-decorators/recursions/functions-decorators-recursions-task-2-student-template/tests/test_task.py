def test_readme_example(task):
    assert task.linear_seq([1, 2, 3, [4, 5, (6, 7)]]) == [1, 2, 3, 4, 5, 6, 7]


def test_empty_and_deep_nesting(task):
    assert task.linear_seq([]) == []
    assert task.linear_seq([[[[1]]], (), (2, [3])]) == [1, 2, 3]

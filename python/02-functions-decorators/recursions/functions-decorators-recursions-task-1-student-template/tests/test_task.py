def test_readme_example(task):
    assert task.seq_sum([1, 2, 3, [4, 5, (6, 7)]]) == 28


def test_empty_and_deep_nesting(task):
    assert task.seq_sum([]) == 0
    assert task.seq_sum([[[[1]]], (), (2, [3])]) == 6

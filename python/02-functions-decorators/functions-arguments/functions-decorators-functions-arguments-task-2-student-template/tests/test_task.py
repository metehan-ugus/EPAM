def test_readme_examples(task):
    assert task.union(('S', 'A', 'M'), ['S', 'P', 'A', 'C']) == {'S', 'P', 'A', 'M', 'C'}
    assert task.intersect(('S', 'A', 'C'), ('P', 'C', 'S'), ('G', 'H', 'S', 'C')) == {'S', 'C'}


def test_mixed_types_return_set(task):
    u = task.union([1, 2], (2, 3), {4})
    i = task.intersect([1, 2, 3], (2, 3), {3, 2, 9})
    assert type(u) is set and u == {1, 2, 3, 4}
    assert type(i) is set and i == {2, 3}

def test_readme_example(task):
    lst = [{"V": "S001"}, {"V": "S002"}, {"VI": "S001"}, {"VI": "S005"},
           {"VII": "S005"}, {"V": "S009"}, {"VIII": "S007"}]
    assert task.check(lst) == {'S005', 'S002', 'S007', 'S001', 'S009'}


def test_multiple_values_per_dict(task):
    assert task.check([{"a": 1, "b": 2}, {"c": 2, "d": 3}]) == {1, 2, 3}


def test_empty_list(task):
    assert task.check([]) == set()

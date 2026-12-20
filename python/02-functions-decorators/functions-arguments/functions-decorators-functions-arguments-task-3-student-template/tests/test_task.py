DICT_1 = {'a': 100, 'b': 200}
DICT_2 = {'a': 200, 'c': 300}
DICT_3 = {'a': 300, 'd': 100}


def test_readme_examples(task):
    assert task.combine_dicts(DICT_1, DICT_2) == {'a': 300, 'b': 200, 'c': 300}
    assert task.combine_dicts(DICT_1, DICT_2, DICT_3) == {'a': 600, 'b': 200, 'c': 300, 'd': 100}


def test_inputs_not_modified(task):
    task.combine_dicts(DICT_1, DICT_2)
    assert DICT_1 == {'a': 100, 'b': 200}

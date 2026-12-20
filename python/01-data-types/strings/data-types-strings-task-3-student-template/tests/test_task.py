def test_double_to_single(task):
    assert task.replacer('"hello"') == "'hello'"


def test_single_to_double(task):
    assert task.replacer("'hello'") == '"hello"'


def test_mixed(task):
    assert task.replacer('He said "it\'s"') == "He said 'it\"s'"


def test_other_characters_unchanged(task):
    assert task.replacer('a^b c') == 'a^b c'


def test_empty(task):
    assert task.replacer('') == ''

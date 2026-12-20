def test_readme_example(task):
    words = ('red', 'white', 'black', 'red', 'green', 'black')
    assert task.sort_unique_elements(words) == ['black', 'green', 'red', 'white']


def test_empty(task):
    assert task.sort_unique_elements(()) == []


def test_single_repeated_word(task):
    assert task.sort_unique_elements(('a', 'a', 'a')) == ['a']

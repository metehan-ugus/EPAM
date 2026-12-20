def test_readme_example_numbers(task):
    assert task.get_pairs([1, 2, 3, 8, 9]) == [(1, 2), (2, 3), (3, 8), (8, 9)]


def test_readme_example_words(task):
    assert task.get_pairs(['need', 'to', 'sleep', 'more']) == [('need', 'to'), ('to', 'sleep'), ('sleep', 'more')]


def test_readme_single_element(task):
    assert task.get_pairs([1]) == []


def test_two_elements(task):
    assert task.get_pairs(['a', 'b']) == [('a', 'b')]

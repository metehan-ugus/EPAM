def test_readme_example(task):
    assert task.get_longest_word('Python is simple and effective!') == 'effective!'


def test_first_of_equal_length(task):
    assert task.get_longest_word('abc def ghi') == 'abc'


def test_various_whitespace(task):
    assert task.get_longest_word('a\tbb\nccc  dd') == 'ccc'


def test_single_word(task):
    assert task.get_longest_word('word') == 'word'

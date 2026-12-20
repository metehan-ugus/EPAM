import inspect


def test_simple_palindrome(task):
    assert task.check_str('racecar') is True


def test_not_palindrome(task):
    assert task.check_str('python') is False


def test_even_length(task):
    assert task.check_str('abba') is True
    assert task.check_str('abca') is False


def test_famous_palindrome(task):
    assert task.check_str('A man, a plan, a canal: Panama') is True


def test_famous_palindrome_2(task):
    assert task.check_str('Was it a car or a cat I saw?') is True


def test_no_reversing_functions(task):
    source = inspect.getsource(task)
    assert 'reversed(' not in source
    assert '[::-1]' not in source
    assert '.reverse(' not in source

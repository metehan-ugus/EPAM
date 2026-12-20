import pytest

CASES = [
    ('', None, -1),
    ('test', None, -1),
    ('    Hi     Python    world!', None, -1),
    ('    set   3     4', None, -1),
    ('Python    2     3', None, 1),
    ('    test     6    7', None, 1),
    ('    Hi     8    9', None, 0),
    ('a b ', None, 1),
    ('   ', None, -1),
    ('a\tb\nc', None, -1),
    (',123,', ',', -1),
    ('a,b,c', ',', 1),
    ('set;:23', ';:', 0),
    ('set;:;:23', ';:', 2),
    ('', ',', -1),
    ('abc', ',', -1),
]


@pytest.mark.parametrize("data, sep, maxsplit", CASES)
def test_same_as_str_split(task, data, sep, maxsplit):
    assert task.split(data, sep=sep, maxsplit=maxsplit) == data.split(sep, maxsplit)


def test_defaults(task):
    assert task.split('  a  b ') == ['a', 'b']

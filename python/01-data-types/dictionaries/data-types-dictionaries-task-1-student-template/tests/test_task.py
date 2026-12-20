def test_readme_example(task):
    assert task.get_dict('Oh, it is python') == {
        " ": 3, ",": 1, "h": 2, "i": 2, "n": 1, "o": 2, "p": 1, "s": 1, "t": 2, "y": 1,
    }


def test_ignores_case(task):
    assert task.get_dict('AaA') == {"a": 3}


def test_empty(task):
    assert task.get_dict('') == {}

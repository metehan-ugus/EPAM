def test_readme_example(task):
    d = task.HistoryDict({"foo": 42})
    d.set_value("bar", 43)
    assert d.get_history() == ["bar"]


def test_empty_history(task):
    assert task.HistoryDict({"foo": 42}).get_history() == []


def test_keeps_only_last_five_keys(task):
    d = task.HistoryDict()
    for key in "abcdefg":
        d.set_value(key, 1)
    assert d.get_history() == ["c", "d", "e", "f", "g"]

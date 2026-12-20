def test_start_value(task):
    c = task.Counter(start=42)
    c.increment()
    assert c.get() == 43


def test_default_start(task):
    c = task.Counter()
    c.increment()
    assert c.get() == 1
    c.increment()
    assert c.get() == 2


def test_stop_value(task, capsys):
    c = task.Counter(start=42, stop=43)
    c.increment()
    assert c.get() == 43
    assert capsys.readouterr().out == ""
    c.increment()
    assert capsys.readouterr().out.strip() == "Maximal value is reached."
    assert c.get() == 43


def test_no_stop_counts_up(task):
    c = task.Counter()
    for _ in range(1000):
        c.increment()
    assert c.get() == 1000

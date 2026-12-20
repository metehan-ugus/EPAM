def test_course(task):
    assert task.Euro.course(task.Pound) == "100.0 GBP for 1 EUR"
    assert task.Dollar.course(task.Pound) == "50.0 GBP for 1 USD"
    assert task.Pound.course(task.Euro) == "0.01 EUR for 1 GBP"


def test_str(task):
    assert str(task.Euro(100)) == "100 EUR"
    assert str(task.Pound(100)) == "100 GBP"
    assert str(task.Dollar(200)) == "200 USD"


def test_euro_to_currency(task):
    e = task.Euro(100)
    d = e.to_currency(task.Dollar)
    assert isinstance(d, task.Dollar) and str(d) == "200.0 USD"
    p = e.to_currency(task.Pound)
    assert isinstance(p, task.Pound) and str(p) == "10000.0 GBP"
    same = e.to_currency(task.Euro)
    assert isinstance(same, task.Euro) and str(same) == "100.0 EUR"


def test_pound_to_currency(task):
    r = task.Pound(100)
    assert str(r.to_currency(task.Dollar)) == "2.0 USD"
    assert str(r.to_currency(task.Euro)) == "1.0 EUR"
    assert str(r.to_currency(task.Pound)) == "100.0 GBP"


def test_add(task):
    e, r, d = task.Euro(100), task.Pound(100), task.Dollar(200)
    assert isinstance(e + r, task.Euro) and str(e + r) == "101.0 EUR"
    assert isinstance(r + d, task.Pound) and str(r + d) == "10100.0 GBP"
    assert isinstance(d + e, task.Dollar) and str(d + e) == "400.0 USD"


def test_comparison(task):
    assert task.Euro(1) == task.Dollar(2)
    assert task.Euro(1) == task.Pound(100)
    assert task.Euro(2) > task.Dollar(2)
    assert task.Pound(10) < task.Dollar(1)
    assert not task.Euro(1) > task.Pound(100)

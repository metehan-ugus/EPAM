def test_readme_example(task):
    assert task.get_fractions('1/3', '5/3') == '1/3 + 5/3 = 6/3'


def test_other_fractions(task):
    assert task.get_fractions('2/7', '3/7') == '2/7 + 3/7 = 5/7'


def test_multi_digit(task):
    assert task.get_fractions('10/15', '12/15') == '10/15 + 12/15 = 22/15'

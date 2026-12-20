FRIENDS = [
    {'name': 'Sam', 'gender': 'male', 'sport': 'Basketball'},
    {'name': 'Emily', 'gender': 'female', 'sport': 'volleyball'},
]


def test_readme_example(task):
    result = task.query(
        FRIENDS,
        task.select('name', 'gender', 'sport'),
        task.field_filter('sport', *('Basketball', 'volleyball')),
        task.field_filter('gender', *('male',)),
    )
    assert result == [{'gender': 'male', 'name': 'Sam', 'sport': 'Basketball'}]


def test_select_columns_without_filters(task):
    assert task.query(FRIENDS, task.select('name')) == [{'name': 'Sam'}, {'name': 'Emily'}]


def test_filter_matches_nothing(task):
    assert task.query(FRIENDS, task.select('name'), task.field_filter('sport', 'chess')) == []

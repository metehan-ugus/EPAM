def test_readme_examples(task):
    assert task.split_by_index("pythoniscool,isn'tit?", [6, 8, 12, 13, 18]) == \
        ["python", "is", "cool", ",", "isn't", "it?"]
    assert task.split_by_index("no luck", [42]) == ["no luck"]


def test_wrong_indexes_ignored(task):
    assert task.split_by_index("pythonis", [6, 42]) == ["python", "is"]


def test_no_indexes(task):
    assert task.split_by_index("abc", []) == ["abc"]

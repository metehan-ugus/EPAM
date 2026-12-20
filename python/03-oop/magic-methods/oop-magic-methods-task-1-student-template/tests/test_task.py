def test_readme_example(task):
    assert task.Counter([1, 2, 3]) + "mississippi" == [
        "1 mississippi", "2 mississippi", "3 mississippi"]


def test_empty_list(task):
    assert task.Counter([]) + "test" == []

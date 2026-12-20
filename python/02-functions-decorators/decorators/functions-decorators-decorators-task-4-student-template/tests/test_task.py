def test_readme_example(task):
    assert task.return_user_id(42) == 43


def test_factory_with_other_lambda(task):
    @task.decorator_apply(lambda x: x * 2)
    def add(a, b):
        return a + b

    assert add(2, 3) == 10

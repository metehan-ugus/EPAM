import time


def test_readme_example(task):
    @task.time_decorator
    def func_add(a, b):
        time.sleep(0.2)
        return a + b

    assert func_add(10, 20) == 30
    assert 0.15 <= task.execution_time['func_add'] < 2


def test_key_is_function_name_and_kwargs_passed(task):
    @task.time_decorator
    def quick(x, y=1):
        return x * y

    assert quick(3, y=4) == 12
    assert 'quick' in task.execution_time
    assert task.execution_time['quick'] >= 0

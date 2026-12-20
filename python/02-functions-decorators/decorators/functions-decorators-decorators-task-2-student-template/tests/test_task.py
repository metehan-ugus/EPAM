import re

LINE = r"foo; args: a=1, b=2; kwargs: c=3; execution time: \d+\.\d{2} sec\."


def test_readme_example(task, tmp_path):
    @task.log
    def foo(a, b, c):
        return a + b + c

    assert foo(1, 2, c=3) == 6
    lines = (tmp_path / 'log.txt').read_text().splitlines()
    assert len(lines) == 1
    assert re.fullmatch(LINE, lines[0])


def test_each_call_is_logged(task, tmp_path):
    @task.log
    def foo(a, b, c):
        pass

    foo(1, 2, c=3)
    foo(1, 2, c=3)
    lines = (tmp_path / 'log.txt').read_text().splitlines()
    assert len(lines) == 2
    assert all(re.fullmatch(LINE, line) for line in lines)

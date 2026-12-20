import re
from contextlib import ContextDecorator

import pytest

LINE = re.compile(
    r"^Start: \d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\.\d+ \| Run: \d+:\d{2}:\d{2}(\.\d+)? \| An error occurred: (.*)$")


def read_lines(path):
    return path.read_text().splitlines()


def test_is_context_decorator(task):
    assert issubclass(task.LogFile, ContextDecorator)


def test_context_manager_no_error(task, tmp_path):
    with task.LogFile("my_trace.log"):
        pass
    lines = read_lines(tmp_path / "my_trace.log")
    assert len(lines) == 1
    m = LINE.match(lines[0])
    assert m and m.group(2) == "None"


def test_decorator_error_logged_and_reraised(task, tmp_path):
    @task.LogFile("my_trace.log")
    def some_func():
        return 1 / 0

    with pytest.raises(ZeroDivisionError):
        some_func()
    lines = read_lines(tmp_path / "my_trace.log")
    assert len(lines) == 1
    m = LINE.match(lines[0])
    assert m and m.group(2) == "division by zero"


def test_append_mode(task, tmp_path):
    (tmp_path / "my_trace.log").write_text("existing\n")

    @task.LogFile("my_trace.log")
    def some_func():
        pass

    some_func()
    some_func()
    lines = read_lines(tmp_path / "my_trace.log")
    assert lines[0] == "existing"
    assert len(lines) == 3
    assert all(LINE.match(line) for line in lines[1:])

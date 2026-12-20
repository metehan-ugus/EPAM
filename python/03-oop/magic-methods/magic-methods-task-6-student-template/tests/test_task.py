import os

import pytest


def test_changes_and_restores_dir(task, tmp_path):
    target = tmp_path / "target"
    target.mkdir()
    before = os.getcwd()
    with task.Cd(str(target)):
        assert os.path.samefile(os.getcwd(), target)
    assert os.getcwd() == before


def test_restores_dir_on_exception(task, tmp_path):
    target = tmp_path / "target"
    target.mkdir()
    before = os.getcwd()
    with pytest.raises(RuntimeError):
        with task.Cd(str(target)):
            raise RuntimeError
    assert os.getcwd() == before


def test_missing_dir_raises(task, tmp_path):
    with pytest.raises(ValueError):
        task.Cd(str(tmp_path / "missing"))


def test_file_raises(task, tmp_path):
    f = tmp_path / "file.txt"
    f.write_text("x")
    with pytest.raises(ValueError):
        task.Cd(str(f))

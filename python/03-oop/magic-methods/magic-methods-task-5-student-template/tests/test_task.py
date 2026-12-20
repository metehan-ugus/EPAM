import os


def test_creates_and_enters_new_dir(task, tmp_path):
    before = os.getcwd()
    with task.TempDir():
        inside = os.getcwd()
        assert inside != before
        assert os.path.isdir(inside)
        assert os.path.dirname(inside) == before
        with open("file.txt", "w") as f:
            f.write("x")
    assert os.getcwd() == before
    assert not os.path.exists(inside)


def test_unique_names(task):
    with task.TempDir():
        first = os.getcwd()
    with task.TempDir():
        second = os.getcwd()
    assert first != second


def test_uses_mkdir_and_rmtree(task, monkeypatch):
    calls = []
    real_mkdir, real_rmtree = task.os.mkdir, task.shutil.rmtree
    monkeypatch.setattr(task.os, "mkdir", lambda *a, **k: (calls.append("mkdir"), real_mkdir(*a, **k)))
    monkeypatch.setattr(task.shutil, "rmtree", lambda *a, **k: (calls.append("rmtree"), real_rmtree(*a, **k)))
    with task.TempDir():
        pass
    assert calls == ["mkdir", "rmtree"]

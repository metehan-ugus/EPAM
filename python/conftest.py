import importlib.util
import sys

import pytest


@pytest.fixture
def task(request):
    """Load <task-folder>/tasks/task.py for the test file in <task-folder>/tests/."""
    task_dir = request.path.parent.parent
    task_file = task_dir / "tasks" / "task.py"
    module_name = f"epam_task_{task_dir.name.replace('-', '_')}"
    spec = importlib.util.spec_from_file_location(module_name, task_file)
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    yield module
    sys.modules.pop(module_name, None)


@pytest.fixture(autouse=True)
def _isolated_cwd(tmp_path, monkeypatch):
    """Files written by tasks (e.g. log.txt) go to a temp dir, not the repo."""
    monkeypatch.chdir(tmp_path)

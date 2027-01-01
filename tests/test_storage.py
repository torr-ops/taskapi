from app.models import Task
from app.storage import load_tasks, save_tasks

def test_load_returns_empty_list_when_file_missing(tmp_path):
    assert load_tasks(tmp_path / "no_existe.json") == []


def test_save_then_load_returns_same_tasks(tmp_path):
    path = tmp_path / "tareas.json"
    tasks = [Task(1, "Estudiar Python"), Task(2, "Practicar SQL", done=True)]

    save_tasks(path, tasks)


    assert load_tasks(path) == tasks
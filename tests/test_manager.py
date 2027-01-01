import pytest

from app.manager import TaskManager, TaskNotFoundError


def test_add_creates_task_with_title():
    manager = TaskManager()


    task = manager.add("Estudiar Python")

    assert task.id == 1
    assert task.title == "Estudiar Python"
    assert task.done is False
    assert len(manager.list()) == 1


def test_complete_marks_task_as_done():
    manager = TaskManager()
    task = manager.add("Practicar SQL")

    manager.complete(task.id)

    assert manager.list()[0].done is True



def test_delete_missing_id_raises_error():
    manager = TaskManager()

    with pytest.raises(TaskNotFoundError):
        manager.delete(99)        
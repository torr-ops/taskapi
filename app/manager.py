from app.models import Task



class TaskNotFoundError(Exception):
    """Se lanza cuando no existe una tarea con el id indicado."""



class TaskManager:
    def __init__(self, tasks: list[Task] | None = None) -> None:
        self._tasks: list[Task] = list(tasks) if tasks else []

    def add(self, title: str) -> Task:
        title = title.strip()
        if not title:
            raise ValueError("El título de la tarea no puede estar vacío.")

        new_id = max((t.id for t in self._tasks), default=0) + 1
        task = Task(id=new_id, title=title)
        self._tasks.append(task)
        return task


    def list(self) -> list[Task]:
        return list(self._tasks)


    def complete(self, task_id: int) -> Task:
        task = self._get(task_id)
        task.done = True
        return task

    def delete(self, task_id: int) -> None:
        task = self._get(task_id)
        self._tasks.remove(task)

    def _get(self, task_id: int) -> Task:
        for task in self._tasks:
            if task.id == task_id:
                return task
        raise TaskNotFoundError(f"No se encontró una tarea con id {task_id}.")
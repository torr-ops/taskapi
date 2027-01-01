import argparse
from pathlib import Path

from app.manager import TaskManager, TaskNotFoundError
from app.storage import load_tasks, save_tasks

DATA_FILE = Path("tareas.json")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Gestor de tareas")
    subparsers = parser.add_subparsers(dest="command", required=True)


    add_cmd = subparsers.add_parser("add", help="Añade una tarea")
    add_cmd.add_argument("title", help="Titulo de la tarea")

    subparsers.add_parser("list", help="Muestra las tareas")

    done_cmd = subparsers.add_parser("done", help="Marca una tarea como completada")
    done_cmd.add_argument("id", type=int)

    delete_cmd = subparsers.add_parser("delete", help="Borra una tarea")
    delete_cmd.add_argument("id", type=int)

    return parser



def main(argv: list[str] | None = None) -> None:
        args = build_parser().parse_args(argv)
        manager = TaskManager(load_tasks(DATA_FILE))

        try:
            if args.command == "add":
                 task = manager.add(args.title)
                 print(f"Tarea añadida con id {task.id}")
            elif args.command == "list":
                 for task in manager.list():
                      marca = "x" if task.done else " "
                      print(f"[{marca}] {task.id}: {task.title}")
            elif args.command == "done":
                 manager.complete(args.id)
                 print(f"Tarea {args.id} marcada como completada")
            elif args.command == "delete":
                 manager.delete(args.id)
                 print(f"Tarea {args.id} borrada")     
        except (ValueError, TaskNotFoundError) as error:
            print(f"Error: {error}")
            return 1


        save_tasks(DATA_FILE, manager.list())
        return 0



if __name__ == "__main__":
     raise SystemExit(main())

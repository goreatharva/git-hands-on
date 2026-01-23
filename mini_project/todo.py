
from __future__ import annotations
import sys
from typing import List, Dict
from storage import load_tasks, save_tasks


def add_task(title: str) -> None:
    title = title.strip()
    if not title:
        print("Task title cannot be empty.")
        return
    tasks: List[Dict] = load_tasks()
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print(f"Added: {title}")


def list_tasks() -> None:
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet.")
        return
    for i, t in enumerate(tasks, start=1):
        status = "✅" if t.get("done") else "⏳"
        print(f"{i}. {status} {t.get('title')}")

def mark_done(index: int) -> None:
    tasks = load_tasks()
    if index < 1 or index > len(tasks):
        print("Invalid index")
        return
    tasks[index - 1]["done"] = True
    save_tasks(tasks)
    print(f"Marked done: {tasks[index - 1]['title']}")

def report() -> None:
    tasks = load_tasks()
    total = len(tasks)
    done = sum(1 for t in tasks if t.get("done"))
    pending = total - done
    print(f"Total: {total}, Done: {done}, Pending: {pending}")

def help_text() -> None:
    print(
        "Usage:\n"
        "  python todo.py add \"Task title\"\n"
        "  python todo.py list\n"
        "  python todo.py done <index>\n"
        "  python todo.py report\n"
    )

def main(argv: List[str]) -> None:
    if len(argv) < 2:
        help_text()
        return
    cmd = argv[1]
    if cmd == "add" and len(argv) >= 3:
        add_task(" ".join(argv[2:]))
    elif cmd == "list":
        list_tasks()
    elif cmd == "done" and len(argv) == 3 and argv[2].isdigit():
        mark_done(int(argv[2]))
    elif cmd == "report":
        report()
    else:
        help_text()

if __name__ == "__main__":
    main(sys.argv)

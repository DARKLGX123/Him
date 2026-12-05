#!/usr/bin/env python3
"""Him: a tiny command-line task tracker.

Him stores tasks in a local JSON file. It is intentionally small and
dependency-free so students and independent developers can read, run, and
extend it easily.
"""

from __future__ import annotations

import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

Task = dict[str, Any]
DEFAULT_DATA_FILE = Path.home() / ".him_tasks.json"


def data_file() -> Path:
    """Return the task file path, honoring HIM_DATA_FILE when set."""
    return Path(os.environ.get("HIM_DATA_FILE", DEFAULT_DATA_FILE))


def load_tasks(path: Path | None = None) -> list[Task]:
    """Load tasks from JSON, returning an empty list for a missing file."""
    task_path = path or data_file()
    if not task_path.exists():
        return []
    with task_path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, list):
        raise ValueError("Task file must contain a JSON list")
    return data


def save_tasks(tasks: list[Task], path: Path | None = None) -> None:
    """Save tasks to JSON, creating parent directories when needed."""
    task_path = path or data_file()
    task_path.parent.mkdir(parents=True, exist_ok=True)
    with task_path.open("w", encoding="utf-8") as handle:
        json.dump(tasks, handle, indent=2)
        handle.write("\n")


def next_id(tasks: list[Task]) -> int:
    """Return the next numeric task id."""
    return max((int(task["id"]) for task in tasks), default=0) + 1


def add_task(title: str, path: Path | None = None) -> Task:
    """Add a task and return it."""
    clean_title = title.strip()
    if not clean_title:
        raise ValueError("Task title cannot be empty")
    tasks = load_tasks(path)
    task = {
        "id": next_id(tasks),
        "title": clean_title,
        "done": False,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    tasks.append(task)
    save_tasks(tasks, path)
    return task


def complete_task(task_id: int, path: Path | None = None) -> Task:
    """Mark a task as done and return it."""
    tasks = load_tasks(path)
    for task in tasks:
        if int(task["id"]) == task_id:
            task["done"] = True
            save_tasks(tasks, path)
            return task
    raise ValueError(f"No task with id {task_id}")


def remove_task(task_id: int, path: Path | None = None) -> Task:
    """Remove a task and return it."""
    tasks = load_tasks(path)
    for index, task in enumerate(tasks):
        if int(task["id"]) == task_id:
            removed = tasks.pop(index)
            save_tasks(tasks, path)
            return removed
    raise ValueError(f"No task with id {task_id}")


def format_task(task: Task) -> str:
    """Format one task for terminal output."""
    status = "x" if task.get("done") else " "
    return f"[{status}] {task['id']}. {task['title']}"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Him: a tiny command-line task tracker")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a task")
    add_parser.add_argument("title", help="Task title")

    subparsers.add_parser("list", help="List tasks")

    done_parser = subparsers.add_parser("done", help="Mark a task as done")
    done_parser.add_argument("id", type=int, help="Task id")

    remove_parser = subparsers.add_parser("remove", help="Remove a task")
    remove_parser.add_argument("id", type=int, help="Task id")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.command == "add":
            task = add_task(args.title)
            print(f"Added: {format_task(task)}")
        elif args.command == "list":
            tasks = load_tasks()
            if not tasks:
                print("No tasks yet.")
            for task in tasks:
                print(format_task(task))
        elif args.command == "done":
            task = complete_task(args.id)
            print(f"Done: {format_task(task)}")
        elif args.command == "remove":
            task = remove_task(args.id)
            print(f"Removed: {format_task(task)}")
    except ValueError as exc:
        parser.exit(2, f"Error: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

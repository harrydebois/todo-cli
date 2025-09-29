#!/usr/bin/env python3

import argparse
import json
from pathlib import Path

TODO_FILE = Path('todo.json')


def load_tasks():
    if TODO_FILE.exists():
        with open(TODO_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    with open(TODO_FILE, 'w', encoding='utf-8') as f:
        json.dump(tasks, f, indent=2)


def add_task(description):
    tasks = load_tasks()
    tasks.append({"description": description, "completed": False})
    save_tasks(tasks)
    print(f"Added task: {description}")


def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return
    for idx, task in enumerate(tasks, 1):
        status = "\u2713" if task["completed"] else " "
        print(f"{idx}. [{status}] {task['description']}")


def complete_task(index):
    tasks = load_tasks()
    try:
        tasks[index - 1]["completed"] = True
        save_tasks(tasks)
        print(f"Marked task {index} as completed.")
    except IndexError:
        print("Invalid task number.")


def delete_task(index):
    tasks = load_tasks()
    try:
        removed = tasks.pop(index - 1)
        save_tasks(tasks)
        print(f"Deleted task: {removed['description']}")
    except IndexError:
        print("Invalid task number.")


def main():
    parser = argparse.ArgumentParser(description="Simple TODO CLI")
    subparsers = parser.add_subparsers(dest='command')
    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('description', help='Task description')
    subparsers.add_parser('list', help='List all tasks')
    complete_parser = subparsers.add_parser('complete', help='Mark a task as completed')
    complete_parser.add_argument('index', type=int, help='Task number to mark as completed')
    delete_parser = subparsers.add_parser('delete', help='Delete a task')
    delete_parser.add_argument('index', type=int, help='Task number to delete')
    args = parser.parse_args()
    if args.command == 'add':
        add_task(args.description)
    elif args.command == 'list':
        list_tasks()
    elif args.command == 'complete':
        complete_task(args.index)
    elif args.command == 'delete':
        delete_task(args.index)
    else:
        parser.print_help()


if __name__ == '__main__':
    main()

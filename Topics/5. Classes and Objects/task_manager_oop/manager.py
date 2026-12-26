import json
import os

from task import Task


class TaskManager:
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self.tasks = []
        self.load()

    def load(self):
        if not os.path.exists(self.filename):
            return
        try:
            with open(self.filename) as f:
                self.tasks = [Task(**data) for data in json.load(f)]
        except (json.JSONDecodeError, TypeError):
            print(f"{self.filename} is damaged, starting empty")
            self.tasks = []

    def save(self):
        with open(self.filename, "w") as f:
            json.dump([t.to_dict() for t in self.tasks], f, indent=2)

    def add(self, title):
        title = title.strip()
        if not title:
            raise ValueError("Title can't be empty")
        self.tasks.append(Task(title))
        self.save()

    def _get(self, number):
        if not 1 <= number <= len(self.tasks):
            raise IndexError("No task with that number")
        return number - 1

    def complete(self, number):
        self.tasks[self._get(number)].mark_done()
        self.save()

    def delete(self, number):
        removed = self.tasks.pop(self._get(number))
        self.save()
        return removed

    def __str__(self):
        if not self.tasks:
            return "No tasks yet"
        return "\n".join(f"{i}. {t}" for i, t in enumerate(self.tasks, 1))

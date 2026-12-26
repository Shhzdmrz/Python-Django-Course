class Task:
    def __init__(self, title, done=False):
        self.title = title
        self.done = done

    def mark_done(self):
        self.done = True

    def to_dict(self):
        return {"title": self.title, "done": self.done}

    def __str__(self):
        mark = "x" if self.done else " "
        return f"[{mark}] {self.title}"

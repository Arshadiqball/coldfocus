"""warmfocus — preload the model a project usually needs."""
from __future__ import annotations


class Warmer:
    def __init__(self) -> None:
        self.last: dict[str, str] = {}
        self.warm: str | None = None

    def note_use(self, project: str, model: str) -> None:
        if not project.strip() or not model.strip():
            raise ValueError("project and model required")
        self.last[project] = model.strip()

    def focus(self, project: str) -> str | None:
        self.warm = self.last.get(project)
        return self.warm

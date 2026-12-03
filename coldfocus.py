"""A project focus is kept only when a model was used there before."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['warmfocus']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import warmfocus

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, known):
    warmer = warmfocus.Warmer()
    if known:
        warmer.note_use("lease", "small")
    model = warmer.focus("lease")
    if model is None:
        return _refuse("cold")
    return _keep(directory, model)

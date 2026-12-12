"""Persistence stub — web layer uses game_bridge.web_save / web_load instead.
These functions are imported by game_bridge.py but the web save system
overrides them entirely.

`saves_dir()` is the one helper every write path consults. It honors the
`SAVES_DIR` env var when set (so Render can point at a mounted disk);
otherwise defaults to `cage_dynasty_web/saves/`.
"""
import json, os
from typing import Optional


def saves_dir() -> str:
    """Canonical saves directory. Env `SAVES_DIR` wins; else falls back
    to `cage_dynasty_web/saves/`. Created on access.
    """
    env = os.environ.get("SAVES_DIR")
    if env:
        os.makedirs(env, exist_ok=True)
        return env
    d = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'saves')
    os.makedirs(d, exist_ok=True)
    return d


def save_game(game_state, slot_name: str) -> bool:
    """Stub — web layer handles saves via web_save()."""
    return True

def load_game(slot_name: str):
    """Stub — web layer handles loads via web_load()."""
    return None

def list_saves():
    """Return available save slots."""
    d = saves_dir()
    saves = []
    for f in os.listdir(d):
        if f.endswith('.json'):
            saves.append(f.replace('.json', ''))
    return saves

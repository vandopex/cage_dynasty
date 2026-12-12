"""Gunicorn config for Render deploy. Matches PA's single-worker shape.

RENDER-PREP1 scope: 1 worker, 1 thread, timeout 120.
Rationale: in-memory GameBridge is per-process (routes.py:234-240 +
app.game_bridges dict). Additional workers would see split in-memory
state over a shared saves file; RENDER-CENSUS1 §C2. Single worker
preserves PA's behavior.
"""
workers = 1
threads = 1
timeout = 120

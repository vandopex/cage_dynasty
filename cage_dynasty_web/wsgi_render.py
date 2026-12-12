"""Render-targeted WSGI entry point.

Same four `sys.path.insert(0, ...)` calls in the same order as the live
PA wsgi (confirmed via Files-API fetch; see outputs/render_census1/b2_diff.txt
— semantic drift between repo wsgi.py and PA live wsgi is whitespace
only). Paths are built relative to this file's location so the module
works wherever the repo is checked out on a Render container.

Also prints one `[BUILD-COMMIT] <sha>` line to stderr at import time
using Render's `RENDER_GIT_COMMIT` env var (per Render docs,
'Environment Variables' → RENDER_GIT_COMMIT: "The commit SHA for a
service or deploy."). Prints 'unknown' if unset (e.g. during local
smoke runs).

Do NOT edit cage_dynasty_web/wsgi.py — that is the PA deploy entry
point and must keep its hardcoded `/home/vandopegaming/...` paths to
match PA's live wsgi.
"""
import sys
import os

_commit = os.environ.get("RENDER_GIT_COMMIT", "unknown")
print(f"[BUILD-COMMIT] {_commit}", file=sys.stderr, flush=True)

_here = os.path.dirname(os.path.abspath(__file__))
_repo = os.path.dirname(_here)

project_home    = _here
systems_path    = os.path.join(_repo, 'systems')
narrative_path  = os.path.join(_repo, 'narrative')
simulation_path = os.path.join(_repo, 'simulation')

for path in [simulation_path, narrative_path, systems_path, project_home]:
    if os.path.exists(path):
        # Remove any existing occurrence first so our intended order is
        # authoritative. gunicorn --chdir pre-inserts the chdir dir into
        # sys.path (gunicorn/app/base.py), which — under PA's `if path
        # not in sys.path` guard — left project_home at the wrong index
        # and routed `import world_init` to simulation/world_init.py. On
        # PA the live wsgi does not hit this because uWSGI does not
        # pre-populate the project dir.
        while path in sys.path:
            sys.path.remove(path)
        sys.path.insert(0, path)

from app import app as application

# After the app import succeeds, name which saves directory the app
# resolved and whether the SAVES_DIR env var is driving it. Prints to
# stderr so it lands in the gunicorn/Render log alongside the import-
# path-proof lines.
from core.persistence import saves_dir as _saves_dir_fn
_sd = _saves_dir_fn()
_sd_env = "set" if os.environ.get("SAVES_DIR") else "unset"
print(f"[SAVES-DIR] {_sd} env={_sd_env}", file=sys.stderr, flush=True)

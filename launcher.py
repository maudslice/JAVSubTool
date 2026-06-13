"""PyInstaller entry script.

PyInstaller treats the spec's analysis target as a top-level script,
which breaks `from .app import main` style relative imports in
`jav_sub_tool/__main__.py`. This wrapper uses an absolute
import so the bundled exe boots cleanly.

`python -m jav_sub_tool` continues to work via __main__.py.
"""

from jav_sub_tool import main

if __name__ == "__main__":
    raise SystemExit(main())

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src import app

for route in app.routes:
    if hasattr(route, "methods"):
        for method in sorted(route.methods - {"HEAD"}):
            print(f"{method:7} {route.path}")

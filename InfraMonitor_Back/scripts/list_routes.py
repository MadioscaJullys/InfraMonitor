import sys
from pathlib import Path

# Ensure package root is on sys.path so imports work when running this script
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from main import app


def main():
    for r in app.routes:
        methods = ','.join(sorted(r.methods)) if getattr(r, 'methods', None) else ''
        print(f"{r.path} -> {methods}")


if __name__ == '__main__':
    main()

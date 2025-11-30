import sys
from pathlib import Path

# Ensure project root is on sys.path when this script is executed directly
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from database import engine
from sqlalchemy import text

try:
    with engine.connect() as conn:
        res = conn.execute(text('SELECT 1'))
        print('OK', res.scalar())
except Exception as e:
    print('ERROR', repr(e))
    sys.exit(1)

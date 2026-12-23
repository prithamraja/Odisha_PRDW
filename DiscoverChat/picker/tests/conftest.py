"""Shared pieces for the picker's tests. No model is called anywhere here."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
for p in (ROOT, ROOT / "Insights" / "src"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

"""Neuro-symbolic system for the PART 2027 shared task (ArgMining @ EACL 2027)."""
from pathlib import Path

# Repository root (src/argpart/__init__.py -> ../../). Requires the editable install
# (`pip install -e .`); scripts build their default paths from it, so they work from
# any working directory.
PROJECT_ROOT = Path(__file__).resolve().parents[2]

"""Run only the focused Number Guessing Game boundary tests."""

from pathlib import Path
import subprocess
import sys


PROJECT_ROOT = Path(__file__).resolve().parents[2]
TEST_FILE = PROJECT_ROOT / "tests" / "test_number_guessing_game_boundaries.py"


if __name__ == "__main__":
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", str(TEST_FILE)],
        cwd=PROJECT_ROOT,
        check=False,
    )
    raise SystemExit(result.returncode)

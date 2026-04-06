"""
Description: entrypoint
"""
from __future__ import annotations
import os
import sys
import subprocess
from pathlib import Path

# Load environment variables from .env if available
try:
    from dotenv import load_dotenv  # type: ignore
    load_dotenv()
except Exception:
    # dotenv is optional at runtime; continue without failing
    pass

def main() -> int:
    repo_root = Path(__file__).resolve().parent
    app_path = repo_root / "frontend" / "app.py"

    if not app_path.exists():
        print(f"Error: Streamlit entrypoint not found at: {app_path}", file=sys.stderr)
        return 1

    # Friendly warning if API key is missing
    if not os.getenv("MISTRAL_API_KEY"):
        print("Warning: MISTRAL_API_KEY is not set. OCR features will fail until you configure it.", file=sys.stderr)

    # Allow users to pass through additional Streamlit args after '--'
    extra_args: list[str] = []
    if "--" in sys.argv:
        dashdash_index = sys.argv.index("--")
        extra_args = sys.argv[dashdash_index + 1 :]

    cmd = [
        sys.executable, "-m", "streamlit", "run", str(app_path)
    ] + extra_args

    # Launch Streamlit
    try:
        return subprocess.call(cmd, env=os.environ.copy())
    except KeyboardInterrupt:
        return 0
    except FileNotFoundError:
        # streamlit not installed in this interpreter
        print(
            "Error: Streamlit is not available in the current environment.\n"
            "Hint: Install dependencies first (e.g., `uv sync`), or run with `uv run python run_conformia.py`.",
            file=sys.stderr,
        )
        return 127


if __name__ == "__main__":
    raise SystemExit(main())

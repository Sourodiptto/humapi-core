# humapi/config.py
from __future__ import annotations

import json
import os
import shutil
import tempfile
from pathlib import Path
from rich.console import Console

console = Console()


def get_config_path() -> Path:
    """
    Resolve the config file path every time (so tests can override via HUMAPI_CONFIG).
    Default: ~/.humapi/config.json
    """
    return Path(os.environ.get("HUMAPI_CONFIG", Path.home() / ".humapi" / "config.json"))


def ensure_config_dir() -> None:
    """Ensure the config directory exists."""
    path = get_config_path()
    path.parent.mkdir(parents=True, exist_ok=True)


def load_config() -> dict:
    """
    Load configuration safely with corruption handling and type checks.
    If corrupted, back up to '<config>.corrupted.json' and return {}.
    """
    ensure_config_dir()
    path = get_config_path()

    if not path.exists():
        return {}

    try:
        with open(path, "r", encoding="utf-8") as f:
            config = json.load(f)

        if not isinstance(config, dict):
            console.print("⚠️ [yellow]Config file is invalid (not a dict). Resetting...[/yellow]")
            return {}

        return config

    except json.JSONDecodeError:
        # Backup corrupted config (append suffix rather than replace extension)
        backup_path = Path(str(path) + ".corrupted.json")
        try:
            shutil.copy(path, backup_path)
            console.print(
                f"⚠️ [yellow]Config corrupted. Backed up to {backup_path}. Resetting...[/yellow]"
            )
        except Exception as e:
            console.print(f"⚠️ [yellow]Config corrupted but backup failed: {e}[/yellow]")
        return {}

    except Exception as e:
        console.print(f"❌ [red]Failed to load config: {e}[/red]")
        return {}


def save_config(config: dict) -> None:
    """
    Save configuration atomically to prevent corruption.
    Writes to a temp file in the same directory, fsyncs, then replaces.
    """
    ensure_config_dir()
    path = get_config_path()

    try:
        # Write to temporary file first (atomic write)
        with tempfile.NamedTemporaryFile(
            "w", dir=str(path.parent), delete=False, encoding="utf-8"
        ) as tmp_file:
            json.dump(config, tmp_file, indent=2)
            tmp_file.flush()
            os.fsync(tmp_file.fileno())
            temp_name = tmp_file.name

        # Replace the old file atomically
        os.replace(temp_name, path)

    except Exception as e:
        console.print(f"❌ [red]Failed to save config: {e}[/red]")


def delete_config() -> None:
    """Delete the config file (disconnect)."""
    path = get_config_path()
    try:
        if path.exists():
            path.unlink()
            console.print("🗑️ [green]Config deleted successfully[/green]")
        else:
            console.print("⚠️ [yellow]No config found to delete[/yellow]")
    except Exception as e:
        console.print(f"❌ [red]Failed to delete config: {e}[/red]")


# --- Backwards-compat alias (deprecated) ---
# Kept so existing code/tests that import CONFIG_PATH don't break.
# NOTE: This is evaluated at import time. For dynamic path resolution in code/tests,
#       prefer calling get_config_path() instead of using this constant.
CONFIG_PATH = get_config_path()

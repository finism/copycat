# Le token est stocké en clair : ce fichier ne doit jamais être partagé.

from __future__ import annotations

from pathlib import Path

from core.config import BASE_DIR

TOKEN_FILE: Path = BASE_DIR / ".copycat_token"


def save_token(token: str) -> None:
    TOKEN_FILE.write_text(token.strip(), encoding="utf-8")


def load_token() -> str | None:
    if not TOKEN_FILE.exists():
        return None
    content = TOKEN_FILE.read_text(encoding="utf-8").strip()
    return content or None


def clear_token() -> None:
    TOKEN_FILE.unlink(missing_ok=True)

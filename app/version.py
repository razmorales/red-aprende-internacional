"""Identificador comprobable de la copia ejecutada, sin exponer configuración."""
from functools import lru_cache
from pathlib import Path
import subprocess


@lru_cache(maxsize=1)
def current_commit():
    try:
        result = subprocess.run(['git', 'rev-parse', 'HEAD'],
            cwd=Path(__file__).resolve().parents[1], capture_output=True,
            text=True, timeout=2, check=True)
        value = result.stdout.strip()
        if len(value) == 40 and all(c in '0123456789abcdef' for c in value):
            return value
    except (OSError, subprocess.SubprocessError):
        pass
    return 'Identificador no disponible en esta copia'

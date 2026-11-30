# Chromium Web Browser (v1.3.2) — Portable Workspace Helper (build 4b7bfd7a)
import json
import os
import platform

APP_METADATA = {
    "name": "Chromium Web Browser",
    "version": "v1.3.2",
    "build_id": "4b7bfd7a",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]

"""Backup ChromaDB data directory.

Run via Windows Task Scheduler nightly:
    python D:\path\to\greensys-backend\scripts\backup_chroma.py
"""
import shutil
import sys
from datetime import datetime
from pathlib import Path

chroma_path = Path(__file__).parent.parent / "data" / "chroma"
backup_dir = Path(__file__).parent.parent / "backup"
backup_dir.mkdir(exist_ok=True)

if not chroma_path.exists():
    print(f"ERROR: ChromaDB path not found: {chroma_path}", file=sys.stderr)
    sys.exit(1)

stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
dest = backup_dir / f"chroma_{stamp}"
shutil.copytree(chroma_path, dest)
print(f"Backup complete: {dest}")

# Keep only last 7 backups
backups = sorted(backup_dir.glob("chroma_*"), reverse=True)
for old in backups[7:]:
    shutil.rmtree(old)
    print(f"Removed old backup: {old}")

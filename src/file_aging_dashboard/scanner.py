from __future__ import annotations
import datetime as dt
from pathlib import Path
from typing import Dict, List
import pandas as pd

def _iter_files(root: Path):
    for p in root.rglob("*"):
        if p.is_file():
            yield p

def scan_directory(root: Path) -> pd.DataFrame:
    rows: List[Dict] = []
    now = dt.datetime.now(dt.timezone.utc).astimezone()
    for p in _iter_files(root):
        try:
            st = p.stat()
            mtime = dt.datetime.fromtimestamp(st.st_mtime).astimezone()
            atime = dt.datetime.fromtimestamp(st.st_atime).astimezone()
            ctime = dt.datetime.fromtimestamp(st.st_ctime).astimezone()
            size = int(st.st_size)
            ext = p.suffix.lower()
            parent = str(p.parent)
            age_days = (now - mtime).total_seconds() / 86400.0

            rows.append({
                "path": str(p),
                "name": p.name,
                "parent": parent,
                "ext": ext if ext else "",
                "size_bytes": size,
                "modified": mtime.isoformat(),
                "accessed": atime.isoformat(),
                "created_ctime": ctime.isoformat(),
                "age_days": round(age_days, 6),
            })
        except Exception as e:
            rows.append({"path": str(p), "error": str(e)})
    df = pd.DataFrame(rows)
    if not df.empty and "size_bytes" in df.columns:
        df["size_mb"] = df["size_bytes"].fillna(0) / (1024 * 1024)
    return df

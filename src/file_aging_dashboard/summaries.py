from __future__ import annotations
import pandas as pd

def compute_summaries(df: pd.DataFrame, stale_days: int) -> dict:
    out = {}
    clean = df[df.get("error").isna()] if "error" in df.columns else df.copy()

    n_files = int(len(clean))
    total_size = float(clean["size_bytes"].sum()) if "size_bytes" in clean else 0.0
    median_age = float(clean["age_days"].median()) if "age_days" in clean and n_files else 0.0
    p95_age = float(clean["age_days"].quantile(0.95)) if "age_days" in clean and n_files else 0.0
    stale_mask = clean["age_days"] >= stale_days if "age_days" in clean else []
    n_stale = int(stale_mask.sum()) if len(clean) else 0
    pct_stale = (100.0 * n_stale / n_files) if n_files else 0.0

    out["high_level"] = {
        "n_files": n_files,
        "total_size_bytes": int(total_size),
        "total_size_gb": round(total_size / (1024**3), 3),
        "median_age_days": round(median_age, 3),
        "p95_age_days": round(p95_age, 3),
        "stale_days_threshold": int(stale_days),
        "stale_files_count": int(n_stale),
        "stale_files_pct": round(pct_stale, 2),
    }

    if "ext" in clean.columns:
        by_ext = (
            clean.groupby("ext", dropna=False)
            .agg(
                files=("path", "count"),
                total_size_bytes=("size_bytes", "sum"),
                median_age_days=("age_days", "median"),
                p90_age_days=("age_days", lambda s: s.quantile(0.90)),
                stale_pct=("age_days", lambda s: (s >= stale_days).mean() * 100.0),
            )
            .reset_index()
            .sort_values(["stale_pct", "files"], ascending=[False, False])
        )
        out["by_ext"] = by_ext

    if "parent" in clean.columns:
        by_dir = (
            clean.groupby("parent", dropna=False)
            .agg(
                files=("path", "count"),
                total_size_bytes=("size_bytes", "sum"),
                median_age_days=("age_days", "median"),
                p90_age_days=("age_days", lambda s: s.quantile(0.90)),
                stale_pct=("age_days", lambda s: (s >= stale_days).mean() * 100.0),
            )
            .reset_index()
            .sort_values(["stale_pct", "files"], ascending=[False, False])
        )
        out["by_dir"] = by_dir

    if "age_days" in clean.columns:
        out["oldest"] = clean.sort_values("age_days", ascending=False).head(100)

    if "size_bytes" in clean.columns:
        out["largest"] = clean.sort_values("size_bytes", ascending=False).head(100)

    return out

from __future__ import annotations
from pathlib import Path
import pandas as pd
from .summaries import compute_summaries

def save_tabular_reports(df: pd.DataFrame, summaries: dict, outdir: Path, stem: str) -> dict:
    outdir.mkdir(parents=True, exist_ok=True)
    outputs = {}

    raw_csv = outdir / f"{stem}_raw.csv"
    raw_json = outdir / f"{stem}_raw.json"
    df.to_csv(raw_csv, index=False)
    df.to_json(raw_json, orient="records", indent=2)
    outputs["raw_csv"] = str(raw_csv)
    outputs["raw_json"] = str(raw_json)

    if "by_ext" in summaries:
        p = outdir / f"{stem}_by_ext.csv"
        summaries["by_ext"].to_csv(p, index=False)
        outputs["by_ext_csv"] = str(p)

    if "by_dir" in summaries:
        p = outdir / f"{stem}_by_dir.csv"
        summaries["by_dir"].to_csv(p, index=False)
        outputs["by_dir_csv"] = str(p)

    if "oldest" in summaries:
        p = outdir / f"{stem}_oldest.csv"
        summaries["oldest"].to_csv(p, index=False)
        outputs["oldest_csv"] = str(p)

    if "largest" in summaries:
        p = outdir / f"{stem}_largest.csv"
        summaries["largest"].to_csv(p, index=False)
        outputs["largest_csv"] = str(p)

    html_path = outdir / f"{stem}_report.html"
    html = build_html_report(df, summaries)
    html_path.write_text(html, encoding="utf-8")
    outputs["html"] = str(html_path)

    return outputs

def build_html_report(df: pd.DataFrame, summaries: dict) -> str:
    hl = summaries.get("high_level", {})
    def _fmt_kv(k, v):
        return f"<tr><td style='padding:6px 10px;border-bottom:1px solid #eee'><b>{k}</b></td><td style='padding:6px 10px;border-bottom:1px solid #eee'>{v}</td></tr>"

    sections = []
    sections.append("""
    <h1 style="font-family:system-ui,Segoe UI,Roboto,Arial">File Aging Dashboard</h1>
    <p style="color:#555">Automatyczny audyt wieku plików (Python, NumPy, Pandas).</p>
    """)

    rows = "".join(_fmt_kv(k, hl[k]) for k in hl.keys())
    sections.append(f"""
    <h2 style="font-family:system-ui">Podsumowanie</h2>
    <table style="border-collapse:collapse">{rows}</table>
    """)

    def _table(df_, title):
        if df_ is None or df_.empty:
            return ""
        return f"<h3 style='font-family:system-ui'>{title}</h3>" + df_.to_html(index=False)

    sections.append(_table(summaries.get("by_ext"), "Wiek i rozmiar według rozszerzeń"))
    sections.append(_table(summaries.get("by_dir").head(50) if summaries.get("by_dir") is not None else None, "TOP 50 katalogów (wg udziału plików zaległych)"))
    sections.append(_table(summaries.get("oldest").head(50) if summaries.get("oldest") is not None else None, "TOP 50 najstarszych plików"))
    sections.append(_table(summaries.get("largest").head(50) if summaries.get("largest") is not None else None, "TOP 50 największych plików"))

    return "<html><head><meta charset='utf-8'></head><body style='max-width:1100px;margin:24px auto'>" + "".join(sections) + "</body></html>"

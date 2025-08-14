from __future__ import annotations
import argparse
import datetime as dt
from pathlib import Path
from .scanner import scan_directory
from .summaries import compute_summaries
from .reports import save_tabular_reports
from .plots import save_plots

def _clean_df(df):
    # Return rows without error column or where error is NaN
    if "error" in df.columns:
        return df[df["error"].isna()]
    return df

def main():
    ap = argparse.ArgumentParser(description="File Aging Dashboard – audyt wieku plików w katalogu.")
    ap.add_argument("--path", type=str, default=str(Path.home() / "Downloads"),
                    help="Katalog startowy (domyślnie ~/Downloads).")
    ap.add_argument("--stale-days", type=int, default=180,
                    help="Próg uznania pliku za 'zaległy' (domyślnie 180).")
    ap.add_argument("--top", type=int, default=30,
                    help="Ile rekordów pokazać w podglądzie w konsoli (domyślnie 30).")
    ap.add_argument("--outdir", type=str, default="reports",
                    help="Folder na raporty (domyślnie ./reports).")
    ap.add_argument("--plots", action="store_true",
                    help="Zapisz również proste wykresy PNG (wymaga matplotlib).")
    args = ap.parse_args()

    root = Path(args.path).expanduser().resolve()
    outdir = Path(args.outdir)
    ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    stem = f"file_aging_{ts}"

    df = scan_directory(root)
    if df.empty:
        print("Brak plików do analizy.")
        return

    summaries = compute_summaries(df, stale_days=args.stale_days)
    outputs = save_tabular_reports(df, summaries, outdir, stem)

    if args.plots:
        try:
            plots = save_plots(df, outdir, stem)
            outputs.update(plots)
        except Exception as e:
            print(f"Nie udało się wygenerować wykresów: {e}")

    # Console preview (robust to missing columns)
    clean = _clean_df(df).copy()
    for col, default in [("ext",""), ("size_mb",0.0), ("age_days",0.0)]:
        if col not in clean.columns:
            clean[col] = default

    preview_cols = ["path", "ext", "size_mb", "age_days"]
    preview = clean[preview_cols].sort_values("age_days", ascending=False).head(args.top)

    print("\n== TOP najstarszych plików ==")
    print(preview.to_string(index=False))

    print("\n== Podsumowanie ==")
    for k, v in summaries.get("high_level", {}).items():
        print(f"{k}: {v}")

    print("\nZapisano pliki:")
    for k, v in outputs.items():
        print(f"  {k}: {v}")

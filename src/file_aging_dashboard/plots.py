from __future__ import annotations
from pathlib import Path
import pandas as pd

def _mpl():
    import matplotlib.pyplot as plt
    return plt

def save_plots(df: pd.DataFrame, outdir: Path, stem: str) -> dict:
    plots = {}
    clean = df[df.get("error").isna()] if "error" in df.columns else df.copy()
    if clean.empty:
        return plots

    plt = _mpl()

    fig1 = plt.figure()
    clean["age_days"].plot(kind="hist", bins=50, title="Histogram: age_days (file modification age)")
    fig1_path = outdir / f"{stem}_hist_age_days.png"
    plt.savefig(fig1_path, bbox_inches="tight")
    plt.close(fig1)
    plots["hist_age_days"] = str(fig1_path)

    fig2 = plt.figure()
    clean["size_mb"].clip(upper=clean["size_mb"].quantile(0.99)).plot(kind="hist", bins=50, title="Histogram: size_mb (clipped at 99th percentile)")
    fig2_path = outdir / f"{stem}_hist_size_mb.png"
    plt.savefig(fig2_path, bbox_inches="tight")
    plt.close(fig2)
    plots["hist_size_mb"] = str(fig2_path)

    fig3 = plt.figure()
    ax = plt.gca()
    ax.scatter(clean["age_days"], clean["size_mb"])
    ax.set_xlabel("age_days")
    ax.set_ylabel("size_mb")
    ax.set_title("Scatter: age_days vs size_mb")
    fig3_path = outdir / f"{stem}_scatter_age_vs_size.png"
    plt.savefig(fig3_path, bbox_inches="tight")
    plt.close(fig3)
    plots["scatter_age_vs_size"] = str(fig3_path)

    return plots

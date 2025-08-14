# File Aging Dashboard (modular package)

Clean, modular **Pandas + NumPy** project that audits file age in any directory.  
Generates CSV/JSON/HTML reports and optional PNG plots. Ships with an installable CLI: **`file-aging`**.

## Install (dev)
```bash
git clone https://github.com/YOUR_USERNAME/file-aging-dashboard.git
cd file-aging-dashboard
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e .
```

## Usage
```bash
file-aging --path ~/Downloads --stale-days 180 --top 50 --plots
```

Outputs saved in `./reports/` with timestamped filenames.

## Modules
- `scanner.py` – recursive scan, metadata collection
- `summaries.py` – per-extension/dir summaries, high-level KPIs
- `reports.py` – CSV/JSON/HTML exports
- `plots.py` – PNG charts (matplotlib)
- `cli.py` – argument parsing and orchestration

## Why this structure?
- Easier testing and maintenance
- Clean separation of concerns
- Looks professional on GitHub/CV

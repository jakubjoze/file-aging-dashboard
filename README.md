# File Aging Dashboard (modular package)

Clean, modular **Pandas + NumPy** project that audits file age in any directory.  
Generates CSV/JSON/HTML reports and optional PNG plots. Ships with an installable CLI: **`file-aging`**.

## Install (dev)
```bash
git clone https://github.com/YOUR_USERNAME/file-aging-dashboard.git
cd file-aging-dashboard
python -m venv .venv
.venv\Scripts\activate 
pip install -e .
```

## Usage
```bash
file-aging --path "C:\Users\<USER>\Documents" --stale-days 365 --top 100 --plots
```

## Modules
- `scanner.py` – recursive scan, metadata collection
- `summaries.py` – per-extension/dir summaries, high-level KPIs
- `reports.py` – CSV/JSON/HTML exports
- `plots.py` – PNG charts (matplotlib)
- `cli.py` – argument parsing and orchestration

## Output Format

Files in `./reports/` (example):

- `*_raw.csv` – raw data (1 row per file)
- `*_raw.json` – raw data in JSON
- `*_by_ext.csv` – summary by extension
- `*_by_dir.csv` – summary by directory
- `*_oldest.csv` – TOP 100 oldest
- `*_largest.csv` – TOP 100 largest
- `*_report.html` – human-readable HTML report

<img width="261" height="606" alt="image" src="https://github.com/user-attachments/assets/48bae50d-354e-48e9-a73f-335c514e89d4" />

<img width="589" height="457" alt="image" src="https://github.com/user-attachments/assets/e121b013-8681-4247-a118-506503ba3551" />

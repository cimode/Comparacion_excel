<h1 align="center">Excel Inventory Comparison</h1>
<p align="center"><b>Python automation that diffs two Excel inventory exports and writes one workbook of flagged records.</b><br><sub>Client project for an operations team</sub></p>
<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/openpyxl-Excel-217346?style=flat-square&logo=microsoftexcel&logoColor=white" alt="openpyxl">
  <img src="https://img.shields.io/badge/Bash-scripts-4EAA25?style=flat-square&logo=gnubash&logoColor=white" alt="Bash">
  <img src="https://img.shields.io/badge/Windows-batch-0078D6?style=flat-square&logo=windows&logoColor=white" alt="Windows batch">
</p>

<table>
<tr><td width="25%"><b>What</b></td><td>Compares a master equipment list with the weekly export; flags new, inactive, reassigned, duplicated and incomplete records.</td></tr>
<tr><td><b>Why it's interesting</b></td><td>Linear-time hash lookups, headers resolved by name, non-destructive two-phase pipeline, and a scheduler installer for non-technical users.</td></tr>
<tr><td><b>Stack</b></td><td>Python 3, openpyxl, python-dotenv, Bash and Windows batch, cron / Windows Task Scheduler</td></tr>
<tr><td><b>Proof</b></td><td>Runs on demand or daily; each run prints a count per category</td></tr>
</table>

## Highlights

- **Comparisons with hash lookups** — each analysis builds a `set` or `dict` of IDs and scans the other sheet once, so a run is linear in rows (`comparacion/analisis_*.py`).
- **Headers resolved by name, not position** — case-insensitive header lookup lets source files reorder columns; names live in one place (`modificacion_carga/helpers.py`, `constants.py`).
- **Two-phase pipeline** — first copies both sources into a new workbook, then runs five analyses on that copy; sources are never modified (`main.py`).
- **Installer for non-technical users** — creates a virtualenv and `.env`, asks for paths and a daily time, and registers a cron or `schtasks` job (`install.sh`, `scheduler.py`).

## Getting started

```bash
./install.sh      # Linux. On Windows run install.bat
./run.sh          # manual run. On Windows run run.bat
./uninstall.sh    # removes the scheduled task (uninstall.bat on Windows)
```

<details><summary><b>Output sheets</b></summary>

Each run writes a timestamped `.xlsx` to `output/` with both source sheets plus five result sheets:

| Sheet | Rule |
| --- | --- |
| `eq nuevos` | Equipment in the weekly export whose ID is not in the master list |
| `eq pasivos` | Equipment in the master list that is missing from the weekly export, or that the export marks with status `P` (inactive) |
| `eq diff PT` | Same ID in both files but a different work center (`Puesto de trabajo`); values are taken from the weekly export |
| `duplicados` | Every row whose ID appears more than once in the master list |
| `Vacio` | Rows from either file with empty or placeholder values (`None`, `null`, `N/A`, `#N/A`), listing which fields are missing and which file they came from |

Every result sheet is written as a native Excel table (filters and banded rows).

</details>

<details><summary><b>Configuration and manual run</b></summary>

The installer creates `.env` if it does not exist:

```bash
FILE_SPLIST=/path/to/master_list.xlsx      # master tracking list
FILE_EQUIPOS=/path/to/weekly_export.xlsx   # current weekly export
SCHEDULE=manual                            # or HH:MM for a daily run
```

To run without the scripts:

```bash
python3 -m venv env && source env/bin/activate
pip install -r requirements.txt
mkdir -p output && python3 main.py
```

`scheduler.py` adds or removes a tagged crontab entry on Linux or a `schtasks` task on Windows.

</details>

<details><summary><b>Project structure</b></summary>

```
main.py                   entry point: load phase, then analysis phase
scheduler.py              cron / schtasks setup and removal
modificacion_carga/       workbook setup, data loading, helpers, constants
comparacion/              one module per analysis + orchestrator
install.* run.* uninstall.*
```

</details>

<details><summary><b>Trade-offs and next steps</b></summary>

- Add pytest cases with small fixture workbooks for each rule.
- Load each workbook once and pass it through the analyses; today every analysis reopens and re-saves the output file.
- Apply the `OUTPUT_DIRECTORY`, `KEEP_LAST_N_FILES` and `LOG_LEVEL` settings: the installer writes them to `.env`, but the code does not use them yet. Replace `print` with `logging`.
- Make `install.sh` portable to macOS (it uses GNU `sed -i`).

</details>

---
<sub>Built by <a href="https://cimodev.vercel.app">Cristian Moreno</a> · <a href="https://www.linkedin.com/in/cristianfmorenoc">LinkedIn</a> · <a href="https://github.com/cimode">More repos</a></sub>

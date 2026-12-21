# Excel Inventory Comparison

Python automation built for a client's operations team: it takes two Excel exports of the same equipment inventory, a master tracking list and the current weekly export, and produces one workbook that flags new, inactive, reassigned, duplicated and incomplete records. It runs on demand or once a day through cron or Windows Task Scheduler.

![Python](https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white)
![openpyxl](https://img.shields.io/badge/openpyxl-Excel-217346?style=flat-square&logo=microsoftexcel&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-scripts-4EAA25?style=flat-square&logo=gnubash&logoColor=white)
![Windows](https://img.shields.io/badge/Windows-batch-0078D6?style=flat-square&logo=windows&logoColor=white)

## What it produces

Each run writes a timestamped `.xlsx` to `output/` with both source sheets plus five result sheets:

| Sheet | Rule |
| --- | --- |
| `eq nuevos` | Equipment in the weekly export whose ID is not in the master list |
| `eq pasivos` | Equipment in the master list that is missing from the weekly export, or that the export marks with status `P` (inactive) |
| `eq diff PT` | Same ID in both files but a different work center (`Puesto de trabajo`); values are taken from the weekly export |
| `duplicados` | Every row whose ID appears more than once in the master list |
| `Vacio` | Rows from either file with empty or placeholder values (`None`, `null`, `N/A`, `#N/A`), listing which fields are missing and which file they came from |

Every result sheet is written as a native Excel table (filters and banded rows), and the run prints a summary with the count per category.

## Highlights

- **Comparisons with hash lookups.** Each analysis builds a `set` or `dict` of IDs from one sheet and scans the other once (`comparacion/analisis_*.py`), so a run is linear in the number of rows rather than comparing every row with every other row.
- **Headers resolved by name, not position.** `get_column_index` in `modificacion_carga/helpers.py` finds columns by case-insensitive header text, so the source files can reorder columns without breaking the script. Header names live in one place, `modificacion_carga/constants.py`.
- **Two-phase pipeline.** `main.py` first builds the workbook and copies both sources into it (`modificacion_carga/`), then runs the five analyses on that copy (`comparacion/comparar_listas.py`). The source files are never modified.
- **Installer for non-technical users.** `install.sh` / `install.bat` create a virtualenv, install dependencies, write a default `.env`, ask for file paths and an optional daily time, and register the job. `scheduler.py` adds or removes a tagged crontab entry on Linux or a `schtasks` task on Windows.

## Tech stack

Python 3, openpyxl, python-dotenv, Bash and Windows batch scripts, cron / Windows Task Scheduler.

## Getting started

```bash
./install.sh      # Linux. On Windows run install.bat
./run.sh          # manual run. On Windows run run.bat
./uninstall.sh    # removes the scheduled task (uninstall.bat on Windows)
```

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

## Project structure

```
main.py                   entry point: load phase, then analysis phase
scheduler.py              cron / schtasks setup and removal
modificacion_carga/       workbook setup, data loading, helpers, constants
comparacion/              one module per analysis + orchestrator
install.* run.* uninstall.*
```

## What I'd do next

- Add pytest cases with small fixture workbooks for each rule.
- Load each workbook once and pass it through the analyses; today every analysis reopens and re-saves the output file.
- Apply the `OUTPUT_DIRECTORY`, `KEEP_LAST_N_FILES` and `LOG_LEVEL` settings: the installer writes them to `.env`, but the code does not use them yet. Replace `print` with `logging`.
- Make `install.sh` portable to macOS (it uses GNU `sed -i`).

---

Built by [Cristian Moreno](https://cimodev.vercel.app) · [LinkedIn](https://www.linkedin.com/in/cristianfmorenoc)

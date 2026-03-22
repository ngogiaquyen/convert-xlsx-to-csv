# Convert XLSX to CSV (Python)

A simple desktop app using `tkinter` to select an Excel file (`.xlsx`/`.xls`) and export it to CSV.

## Requirements

- Python 3.8+
- pandas
- openpyxl
- tkinter (built-in with standard Python on Windows)

## Install

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python python.py
```

## Features

- Select an Excel file
- Select output folder (leave blank to save next to source file)
- Convert data to UTF-8 with BOM CSV (`utf-8-sig`)


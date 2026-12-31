# Automated Reporting Workbook

A Streamlit application that accepts a user's CSV or Excel file, lets the user map their column names, validates and cleans the data, displays sales KPIs and charts, and creates a downloadable Excel workbook.

## Requirements
- Python 3.9 or newer
- Internet connection for the first-time package installation

## Run locally

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. (Recommended) Create and activate a virtual environment:

   **Windows PowerShell**
   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   **Windows Git Bash**
   ```bash
   python -m venv .venv
   source .venv/Scripts/activate
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```
5. Start the application:
   ```bash
   python -m streamlit run app.py
   ```
6. Open the local URL shown in the terminal (usually http://localhost:8501).
7. Upload your own `.csv`, `.xlsx`, or `.xls` file.
8. Map the Date and Sales columns (required). Map Profit, Region, and Category when those fields exist.
9. Click **Generate report** and download the Excel workbook.

## Data handling
- Date and Sales are required for the current report.
- Profit, Region, and Category are optional.
- Rows with invalid/missing Date or Sales values are excluded.
- Missing Profit values are set to 0 when a Profit column is mapped.
- Missing Region and Category values are labeled `Unknown`.
- Exact duplicate rows in the mapped reporting data are removed.
- The original uploaded file is not changed.

## Supported inputs
- CSV (`.csv`)
- Excel (`.xlsx`, `.xls`)

The app processes the uploaded file in the current Streamlit session. It does not automatically upload data to a public server or save the user's original file.

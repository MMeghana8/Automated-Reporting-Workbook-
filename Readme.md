# 📊 Automated Reporting Workbook

A Streamlit-based data reporting application that allows users to upload CSV or Excel files, map their columns, clean and validate data, analyze sales performance, visualize insights, and download a formatted Excel report.

## ✨ Features

- **File Upload:** Supports CSV, XLSX, and XLS files.
- **Data Preview:** Preview uploaded datasets before processing.
- **Column Mapping:** Map Date, Sales, Profit, Region, and Category columns.
- **Data Cleaning:** Handle missing values, invalid dates, invalid sales values, and duplicate records.
- **Sales Analytics:** Calculate total sales, total profit, valid records, and average sales.
- **Interactive Visualizations:** Generate sales trends, regional sales charts, and category-wise sales charts.
- **Excel Export:** Download a workbook containing cleaned data and summary reports.

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Plotly
- OpenPyXL

## 📋 Requirements

- Python 3.9 or newer
- Internet connection for initial dependency installation

## 🚀 Run Locally

### 1. Download the repository

Clone the repository:

```bash
git clone https://github.com/MMeghana8/Automated-Reporting-Workbook-.git
```

Navigate into the project directory:

```bash
cd Automated-Reporting-Workbook-
```

Alternatively, download the repository as a ZIP file and extract it.

### 2. Create a virtual environment

**Windows (PowerShell):**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

**Windows (Git Bash):**

```bash
python -m venv .venv
source .venv/Scripts/activate
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the application

```bash
python -m streamlit run app.py
```

### 5. Open the application

Open the local URL displayed in your terminal:

http://localhost:8501

## 📂 Project Structure

```text
Automated-Reporting-Workbook/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── data/
    └── sample_sales.csv
```

## 📊 How to Use

1. Upload your CSV or Excel file.
2. Preview the uploaded dataset.
3. Select the appropriate columns for Date and Sales.
4. Optionally map Profit, Region, and Category.
5. Click **Generate report**.
6. Review the cleaned dataset and calculated KPIs.
7. Explore the interactive charts.
8. Download the generated Excel workbook.

## 🧹 Data Cleaning and Validation

- Date and Sales columns are required.
- Profit, Region, and Category columns are optional.
- Rows with missing or invalid dates and sales values are removed.
- Missing Profit values are replaced with `0` when a Profit column is mapped.
- Missing Region and Category values are labeled `Unknown`.
- Duplicate rows in the mapped reporting dataset are removed.
- The original uploaded file remains unchanged.

## 📁 Supported File Formats

| File format | Extension |
|---|---|
| CSV | `.csv` |
| Excel Workbook | `.xlsx` |
| Excel (Legacy) | `.xls` |

## 📥 Excel Report Output

The generated Excel workbook contains four worksheets:

1. **Cleaned Data** – Validated and cleaned reporting data.
2. **Summary** – Sales KPIs and data-cleaning statistics.
3. **Region Summary** – Sales grouped by region.
4. **Category Summary** – Sales grouped by category.

## 🔒 Data Handling

Files are processed within the current Streamlit application session. The application does not modify the original uploaded file or automatically save the uploaded dataset to a public repository.

## 🌐 Live Application

[Open Automated Reporting Workbook](https://mg5pnkacm4sxaappjayonfw.streamlit.app/)

## 👩‍💻 Author

**M. Meghana**

[GitHub](https://github.com/MMeghana8) | [LinkedIn](https://www.linkedin.com/in/m-meghana-9a0b68333/)

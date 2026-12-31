from pathlib import Path
from io import BytesIO

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Automated Reporting Workbook",
    page_icon="📊",
    layout="wide",
)

st.title("📊 Automated Reporting Workbook")
st.write(
    "Upload a CSV or Excel file, map its columns, and generate a cleaned "
    "dataset, summary metrics, charts, and a downloadable Excel report."
)

st.info(
    "Your file is processed in this app session. The original uploaded file "
    "is not modified."
)

uploaded_file = st.file_uploader(
    "Upload your data file",
    type=["csv", "xlsx", "xls"],
    help="Supported formats: CSV and Excel (.xlsx, .xls).",
)

if uploaded_file is None:
    st.markdown("### How to use")
    st.markdown(
        "1. Upload your own CSV or Excel file.\n"
        "2. Choose which uploaded columns represent Date, Sales, Profit, Region, and Category.\n"
        "3. Click **Generate report**.\n"
        "4. Review the cleaned data and charts, then download the Excel report."
    )
    st.stop()

# Read uploaded data
try:
    file_name = uploaded_file.name.lower()
    if file_name.endswith(".csv"):
        raw_df = pd.read_csv(uploaded_file)
    else:
        excel_file = pd.ExcelFile(uploaded_file)
        if len(excel_file.sheet_names) > 1:
            selected_sheet = st.selectbox("Choose Excel sheet", excel_file.sheet_names)
        else:
            selected_sheet = excel_file.sheet_names[0]
        raw_df = pd.read_excel(uploaded_file, sheet_name=selected_sheet)
except Exception as exc:
    st.error(f"Could not read this file. Check that it is a valid CSV or Excel file. Details: {exc}")
    st.stop()

if raw_df.empty:
    st.error("The uploaded file has no data rows.")
    st.stop()

# Normalize header text while preserving original names for mapping.
raw_df.columns = [str(col).strip() for col in raw_df.columns]
if raw_df.columns.duplicated().any():
    st.error("Your file contains duplicate column headings. Rename the duplicate headings and upload it again.")
    st.stop()

st.subheader("1. Preview uploaded data")
st.caption(f"File: {uploaded_file.name} · {len(raw_df):,} rows · {len(raw_df.columns):,} columns")
st.dataframe(raw_df.head(20), use_container_width=True)

st.subheader("2. Map your columns")
st.write(
    "Select the column in your file that matches each reporting field. "
    "Date and Sales are required; Profit, Region, and Category are optional."
)

columns = list(raw_df.columns)
not_available = "— Not available —"
options = [not_available] + columns

def guess_column(candidates):
    normalized = {str(c).strip().lower().replace(" ", "_"): c for c in columns}
    for candidate in candidates:
        if candidate in normalized:
            return normalized[candidate]
    for c in columns:
        name = str(c).strip().lower().replace(" ", "_")
        if any(candidate in name for candidate in candidates):
            return c
    return not_available

c1, c2 = st.columns(2)
with c1:
    date_col = st.selectbox("Date column (required)", options,
                            index=options.index(guess_column(["date", "order_date", "invoice_date", "transaction_date"])))
    sales_col = st.selectbox("Sales / Revenue column (required)", options,
                             index=options.index(guess_column(["sales", "revenue", "amount", "total_sales", "total_amount"])))
    profit_col = st.selectbox("Profit column (optional)", options,
                              index=options.index(guess_column(["profit", "net_profit", "gross_profit"])))
with c2:
    region_col = st.selectbox("Region / Location column (optional)", options,
                              index=options.index(guess_column(["region", "location", "area", "state", "city"])))
    category_col = st.selectbox("Category / Product type column (optional)", options,
                                index=options.index(guess_column(["category", "product_type", "product_category", "product"])))

if date_col == not_available or sales_col == not_available:
    st.warning("Please select both a Date column and a Sales / Revenue column to continue.")
    st.stop()

if len({date_col, sales_col, profit_col, region_col, category_col} - {not_available}) != len(
    [x for x in [date_col, sales_col, profit_col, region_col, category_col] if x != not_available]
):
    st.error("Each reporting field must use a different source column. Please check your selections.")
    st.stop()

if not st.button("Generate report", type="primary", use_container_width=True):
    st.stop()

# Build a consistent reporting dataset from the user's selected columns.
mapping = {
    "Date": date_col,
    "Sales": sales_col,
    "Profit": profit_col,
    "Region": region_col,
    "Category": category_col,
}
clean_df = pd.DataFrame(index=raw_df.index)
for target, source in mapping.items():
    if source != not_available:
        clean_df[target] = raw_df[source]
    else:
        clean_df[target] = pd.NA

original_count = len(clean_df)
clean_df["Date"] = pd.to_datetime(clean_df["Date"], errors="coerce")
clean_df["Sales"] = pd.to_numeric(
    clean_df["Sales"].astype(str).str.replace(",", "", regex=False).str.replace("₹", "", regex=False).str.replace("$", "", regex=False).str.strip(),
    errors="coerce",
)

if profit_col != not_available:
    clean_df["Profit"] = pd.to_numeric(
        clean_df["Profit"].astype(str).str.replace(",", "", regex=False).str.replace("₹", "", regex=False).str.replace("$", "", regex=False).str.strip(),
        errors="coerce",
    )

# Keep rows with valid dates and sales values; fill optional descriptive fields.
invalid_required = clean_df["Date"].isna() | clean_df["Sales"].isna()
removed_invalid = int(invalid_required.sum())
clean_df = clean_df.loc[~invalid_required].copy()

if profit_col != not_available:
    clean_df["Profit"] = clean_df["Profit"].fillna(0)
else:
    clean_df["Profit"] = pd.NA

for col in ["Region", "Category"]:
    clean_df[col] = clean_df[col].fillna("Unknown").astype(str).str.strip()
    clean_df.loc[clean_df[col].isin(["", "nan", "None", "<NA>"]), col] = "Unknown"

before_duplicates = len(clean_df)
clean_df = clean_df.drop_duplicates().reset_index(drop=True)
removed_duplicates = before_duplicates - len(clean_df)

if clean_df.empty:
    st.error("No usable rows remain. Check that your selected Date and Sales columns contain valid values.")
    st.stop()

clean_df = clean_df.sort_values("Date").reset_index(drop=True)
total_sales = float(clean_df["Sales"].sum())
total_profit = float(clean_df["Profit"].sum()) if profit_col != not_available else None
total_records = len(clean_df)
average_sales = total_sales / total_records if total_records else 0

st.success("Report generated successfully.")
st.subheader("3. Data cleaning results")
m1, m2, m3 = st.columns(3)
m1.metric("Input rows", f"{original_count:,}")
m2.metric("Rows removed (invalid date / sales)", f"{removed_invalid:,}")
m3.metric("Duplicate rows removed", f"{removed_duplicates:,}")
st.caption("Rows with missing/invalid dates or sales values are excluded. Missing optional Region/Category values become 'Unknown'. Missing Profit values become 0 when a Profit column is mapped.")

st.subheader("4. Key performance indicators")
k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Sales", f"{total_sales:,.2f}")
k2.metric("Total Profit", f"{total_profit:,.2f}" if total_profit is not None else "Not provided")
k3.metric("Valid Records", f"{total_records:,}")
k4.metric("Average Sales per Record", f"{average_sales:,.2f}")

st.subheader("5. Cleaned data")
st.dataframe(clean_df, use_container_width=True)

chart_left, chart_right = st.columns(2)
with chart_left:
    if (clean_df["Region"] != "Unknown").any():
        region_sales = clean_df.groupby("Region", as_index=False)["Sales"].sum().sort_values("Sales", ascending=False)
        st.plotly_chart(px.bar(region_sales, x="Region", y="Sales", title="Sales by Region"), use_container_width=True)
    else:
        st.info("Map a Region / Location column to generate the regional sales chart.")
with chart_right:
    if (clean_df["Category"] != "Unknown").any():
        category_sales = clean_df.groupby("Category", as_index=False)["Sales"].sum()
        st.plotly_chart(px.pie(category_sales, names="Category", values="Sales", title="Sales by Category"), use_container_width=True)
    else:
        st.info("Map a Category / Product column to generate the category chart.")

trend = clean_df.groupby("Date", as_index=False)["Sales"].sum()
st.plotly_chart(
    px.line(trend, x="Date", y="Sales", markers=True, title="Sales Trend"),
    use_container_width=True,
)

# Create downloadable Excel workbook in memory.
summary_rows = [
    ("Total Sales", total_sales),
    ("Total Profit", total_profit if total_profit is not None else "Not provided"),
    ("Valid Records", total_records),
    ("Average Sales per Record", average_sales),
    ("Input Rows", original_count),
    ("Rows Removed - Invalid Date/Sales", removed_invalid),
    ("Duplicate Rows Removed", removed_duplicates),
]
summary_df = pd.DataFrame(summary_rows, columns=["Metric", "Value"])
region_summary = clean_df.groupby("Region", as_index=False)["Sales"].sum()
category_summary = clean_df.groupby("Category", as_index=False)["Sales"].sum()

output = BytesIO()
try:
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        clean_df.to_excel(writer, sheet_name="Cleaned Data", index=False)
        summary_df.to_excel(writer, sheet_name="Summary", index=False)
        region_summary.to_excel(writer, sheet_name="Region Summary", index=False)
        category_summary.to_excel(writer, sheet_name="Category Summary", index=False)
except Exception as exc:
    st.error(f"Could not create the Excel report: {exc}")
    st.stop()

st.subheader("6. Download your report")
st.download_button(
    label="📥 Download Automated Reporting Workbook (.xlsx)",
    data=output.getvalue(),
    file_name="Automated_Reporting_Workbook.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    use_container_width=True,
)
st.caption("The Excel workbook contains Cleaned Data, Summary, Region Summary, and Category Summary sheets.")

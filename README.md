# Final-_analytics_demo
# 🧹 Automated Data Cleaning & Reporting Pipeline
A dynamic, automated data engineering tool built with Python and Streamlit. This application eliminates manual data wrangling by automatically ingesting raw datasets, profiling data health, executing a comprehensive cleaning pipeline, and generating a visual summary report with a 1-click export of the preprocessed data.
🚀 Key Features
Automated Data Ingestion: Dynamically scans a designated local directory, automatically bypassing common text-encoding errors (UnicodeDecodeError) to reliably load messy CSV files.
Pre-Cleaning Health Profiling: Calculates and displays immediate baseline metrics including total row counts, exact duplicates, and missing values (NaNs) before any processing occurs.
Intelligent Cleaning Engine:
Deduplication: Automatically identifies and removes duplicate rows.
Text Standardization: Automatically detects string columns, strips hidden whitespace, and standardizes capitalization (Title Case) to ensure consistency for BI tools.
Smart Imputation: Automatically detects numerical columns and fills missing values with the median (preserving data distribution), while filling missing text/categorical data with "Unknown".
Automated Visual Reporting: Generates interactive Plotly dashboards comparing "Before & After" data health, alongside a data-type distribution breakdown.
One-Click Export: Provides a seamless download button to instantly export the fully cleaned, analysis-ready dataset directly to your local machine.
🛠️ Tech Stack
Python: Core programming language.
Streamlit: Web framework for the interactive UI and reporting dashboard.
Pandas: Heavy-lifting data manipulation, cleaning algorithms, and type detection.
Plotly Express / Graph Objects: Interactive visual summary generation.
⚙️ How the Automation Works
Unlike hardcoded scripts, this pipeline uses dynamic data-type detection (df.select_dtypes()). This means the tool is dataset-agnostic. You can feed it sales data, HR records, or real estate listings, and it will automatically know which columns require mathematical imputation (median) and which require text standardization.
💻 Installation & Setup
1. Clone or Download the Repository
Save the data_pipeline.py script to your local machine.
2. Install Dependencies
Open your terminal or PowerShell and run the following command to install the required Python libraries:

import os
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import io

# --- STREAMLIT UI SETUP ---
st.set_page_config(page_title="Automated Data Pipeline", layout="wide")
st.title("🧹 Automated Data Cleaning & Reporting")
st.markdown("This pipeline automatically detects, cleans, and standardizes messy datasets, generating a health report.")

# --- 1. DATA INGESTION ---
file_path = r"C:\Users\prasa\OneDrive\Documents\sales_data"
files_list = os.listdir(file_path)

csv_file = None
for file in files_list:
    if file.endswith('.csv'):
        csv_file = os.path.join(file_path, file)
        break

@st.cache_data
def load_raw_data(filepath):
    if filepath is None:
        return None
    # Load with ignore to bypass weird encodings automatically
    return pd.read_csv(filepath, encoding='utf-8', encoding_errors='ignore')

raw_df = load_raw_data(csv_file)

if raw_df is None or raw_df.empty:
    st.error("No CSV found in the target directory.")
    st.stop()

# --- 2. PRE-CLEANING DATA HEALTH REPORT ---
st.header("1. Raw Data Health Profiling")

# Calculate initial metrics
initial_rows, initial_cols = raw_df.shape
initial_duplicates = raw_df.duplicated().sum()
initial_missing = raw_df.isnull().sum().sum()

col1, col2, col3 = st.columns(3)
col1.metric("Total Rows (Raw)", initial_rows)
col2.metric("Duplicate Rows", initial_duplicates, delta_color="inverse")
col3.metric("Missing Values (NaNs)", initial_missing, delta_color="inverse")

# --- 3. THE AUTOMATED CLEANING ENGINE ---
st.header("2. Automated Cleaning Execution")

def automate_cleaning(df):
    clean_df = df.copy()
    
    # Action 1: Drop Duplicates
    clean_df = clean_df.drop_duplicates()
    
    # Action 2: Standardize Text (Strip whitespace, capitalize)
    # Finds all columns containing text (objects)
    text_cols = clean_df.select_dtypes(include=['object']).columns
    for col in text_cols:
        clean_df[col] = clean_df[col].astype(str).str.strip().str.title()
        
    # Action 3: Handle Missing Values
    # Fill missing numbers with the median
    num_cols = clean_df.select_dtypes(include=['number']).columns
    for col in num_cols:
        clean_df[col] = clean_df[col].fillna(clean_df[col].median())
        
    # Fill missing text with 'Unknown'
    for col in text_cols:
        # Replace 'Nan' or 'None' strings that might have been casted
        clean_df[col] = clean_df[col].replace({'Nan': 'Unknown', 'None': 'Unknown', '': 'Unknown'})
        clean_df[col] = clean_df[col].fillna('Unknown')
        
    return clean_df

# Run the automation
with st.spinner('Running automated cleaning scripts...'):
    cleaned_df = automate_cleaning(raw_df)

st.success("✅ Data pipeline executed successfully!")

# Calculate final metrics
final_rows = cleaned_df.shape[0]
final_missing = cleaned_df.isnull().sum().sum()

col1, col2, col3 = st.columns(3)
col1.metric("Total Rows (Cleaned)", final_rows, delta=f"{final_rows - initial_rows} rows dropped")
col2.metric("Remaining Duplicates", cleaned_df.duplicated().sum())
col3.metric("Remaining Missing Values", final_missing)

# --- 4. VISUAL SUMMARY REPORT ---
st.header("3. Automated Visual Summary")

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.subheader("Missing Values: Before vs After")
    # Bar chart comparing missing values
    missing_data = pd.DataFrame({
        'Status': ['Raw Data', 'Cleaned Data'],
        'Missing Values': [initial_missing, final_missing]
    })
    fig_missing = px.bar(missing_data, x='Status', y='Missing Values', color='Status', 
                         color_discrete_map={'Raw Data': 'red', 'Cleaned Data': 'green'})
    st.plotly_chart(fig_missing, use_container_width=True)

with chart_col2:
    st.subheader("Data Type Distribution")
    # Pie chart showing the types of data automatically processed
    dtypes_count = cleaned_df.dtypes.value_counts().reset_index()
    dtypes_count.columns = ['Data Type', 'Count']
    dtypes_count['Data Type'] = dtypes_count['Data Type'].astype(str)
    fig_dtypes = px.pie(dtypes_count, names='Data Type', values='Count', hole=0.4)
    st.plotly_chart(fig_dtypes, use_container_width=True)

# --- 5. AUTOMATED EXPORT ---
st.header("4. Export Cleaned Dataset")
st.markdown("Download the fully preprocessed file, ready for machine learning or Power BI.")

# Convert the cleaned dataframe to a CSV in memory for downloading
csv_buffer = io.StringIO()
cleaned_df.to_csv(csv_buffer, index=False)
csv_data = csv_buffer.getvalue()

st.download_button(
    label="⬇️ Download Cleaned Data (CSV)",
    data=csv_data,
    file_name="Automated_Clean_Data.csv",
    mime="text/csv"
)

with st.expander("🔍 Preview Cleaned Data"):
    st.dataframe(cleaned_df.head(50), use_container_width=True)

import os
import pandas as pd

# Absolute path to the data folder
DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "sales.csv")

# Load dataset
try:
    df = pd.read_csv(DATA_PATH)
except FileNotFoundError:
    print(f"Error: {DATA_PATH} not found.")
    df = pd.DataFrame()

# Tool: summary of dataset
def dataset_summary():
    """Returns summary statistics of the sales dataset"""
    if df.empty:
        return "Dataset is empty or not found."
    return df.describe().to_string()

# Tool: total revenue
def total_revenue():
    """Returns total revenue from sales dataset"""
    if df.empty:
        return "Dataset is empty or not found."
    if "Revenue" not in df.columns:
        return "Column 'Revenue' not found in dataset."
    return f"Total Revenue: {df['Revenue'].sum()}"
import sys
print("Running script from:", sys.argv[0])


import pandas as pd
import numpy as np
import os

# ---------- Step 1: Load CSV ----------
file_path = r"C:\TCSCVS\signals_jan1_8.csv"  # Correct CSV path

# Check if file exists
if not os.path.exists(file_path):
    raise FileNotFoundError(f"CSV file not found at {file_path}")

df = pd.read_csv(file_path, on_bad_lines='skip')

# ---------- Step 2: Standardize column names ----------
df.columns = df.columns.str.strip().str.upper()

# ---------- Step 3: Parse DATE ----------
if 'DATE' not in df.columns:
    raise ValueError("CSV must have a 'DATE' column")
df['DATE'] = pd.to_datetime(df['DATE'], errors='coerce')

# Sort by date
df = df.sort_values('DATE').reset_index(drop=True)

# ---------- Step 4: Ensure numeric columns ----------
numeric_cols = ['OPEN', 'HIGH', 'LOW', 'CLOSE', 'VOLUME']
for col in numeric_cols:
    if col not in df.columns:
        raise ValueError(f"Column '{col}' not found in CSV")
    df[col] = pd.to_numeric(df[col], errors='coerce')

# ---------- Step 5: Calculate moving averages ----------
df['MA50'] = df['CLOSE'].rolling(50, min_periods=1).mean()
df['MA20'] = df['CLOSE'].rolling(20, min_periods=1).mean()

# ---------- Step 6: Generate signals ----------
df['signal'] = np.where(df['MA20'] > df['MA50'], 'BUY', 'SELL')

# ---------- Step 7: Save signals ----------
output_file = r"C:\TCSCVS\signals_jan1_8_output.csv"
df.to_csv(output_file, index=False)

print(f"Signals saved to {output_file}")
print(df[['DATE', 'CLOSE', 'MA20', 'MA50', 'signal']].tail(10))

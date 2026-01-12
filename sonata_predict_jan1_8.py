import sys
import os
import pandas as pd
import matplotlib.pyplot as plt

# ------------------ DEBUG ------------------
print("Running script from:", sys.argv[0])

# ------------------ Step 1: Load CSV ------------------
file_path = r"C:\TCSCVS\signals_jan1_8.csv"

if not os.path.exists(file_path):
    raise FileNotFoundError(f"CSV file not found at {file_path}")

df = pd.read_csv(file_path)

print("Detected columns:", df.columns.tolist())

# ------------------ Step 2: Validate columns ------------------
required_cols = ['Date', 'Predicted_Signal']
for col in required_cols:
    if col not in df.columns:
        raise ValueError(f"Required column '{col}' not found")

# ------------------ Step 3: Parse Date ------------------
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
df = df.dropna(subset=['Date']).sort_values('Date').reset_index(drop=True)

# ------------------ Step 4: Normalize signals ------------------
df['Predicted_Signal'] = (
    df['Predicted_Signal']
    .astype(str)
    .str.strip()
    .str.upper()
)

print("\nSignal distribution:")
print(df['Predicted_Signal'].value_counts())

# ------------------ Step 5: Map signals (SELL / HOLD / BUY) ------------------
signal_map = {
    'SELL': 0,
    'HOLD': 1,
    'BUY': 2
}

df['Signal_Value'] = df['Predicted_Signal'].map(signal_map)

# ------------------ Step 6: Save cleaned output ------------------
output_file = r"C:\TCSCVS\signals_jan1_8_final.csv"
df.to_csv(output_file, index=False)
print(f"\nFinal cleaned signals saved to: {output_file}")

# ------------------ Step 7: Visualize ------------------
plt.figure(figsize=(10, 4))
plt.scatter(df['Date'], df['Signal_Value'])

plt.yticks([0, 1, 2], ['SELL', 'HOLD', 'BUY'])
plt.xlabel('Date')
plt.ylabel('Signal')
plt.title('Sonata – Predicted Signals (Jan 1–8)')
plt.grid(True)

plt.show()

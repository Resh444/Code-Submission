import pandas as pd
import matplotlib.pyplot as plt

# ---------- Step 1: Load CSV safely ----------
file_path = r"C:\TCSCVS\merged.csv"
df = pd.read_csv(file_path, on_bad_lines='skip')

# Strip spaces from column names
df.columns = df.columns.str.strip()

# Drop duplicates
df = df.drop_duplicates()

# ---------- Step 2: Clean data ----------
# Convert DATE to datetime
# Try common formats, fallback to coercion
for fmt in ("%d-%m-%Y", "%d/%m/%Y", "%Y-%m-%d"):
    try:
        df['Date'] = pd.to_datetime(df['DATE'], format=fmt, errors='coerce')
        if df['Date'].notna().sum() > 0:
            break
    except:
        continue
# Drop rows where Date could not be parsed
df = df.dropna(subset=['Date'])

# Convert CLOSE to numeric, handle commas
df['Close'] = pd.to_numeric(df['CLOSE'].astype(str).str.replace(',', ''), errors='coerce')
df = df.dropna(subset=['Close'])
df = df[df['Close'] > 0]  # remove zeros

# Sort by date
df.sort_values('Date', inplace=True)
df.reset_index(drop=True, inplace=True)

# Debug prints
print("Data types:\n", df.dtypes)
print("Head of cleaned data:\n", df[['Date','Close']].head())

# ---------- Step 3: Technical indicators ----------
df['Return'] = df['Close'].pct_change()
df['MA50'] = df['Close'].rolling(50).mean()
df['MA200'] = df['Close'].rolling(200).mean()

# RSI (14-day)
delta = df['Close'].diff()
gain = delta.clip(lower=0)
loss = -delta.clip(upper=0)
avg_gain = gain.rolling(14).mean()
avg_loss = loss.rolling(14).mean()
rs = avg_gain / avg_loss
df['RSI'] = 100 - (100 / (1 + rs))

# MACD
ema12 = df['Close'].ewm(span=12, adjust=False).mean()
ema26 = df['Close'].ewm(span=26, adjust=False).mean()
df['MACD'] = ema12 - ema26
df['MACD_Signal'] = df['MACD'].ewm(span=9, adjust=False).mean()

# Bollinger Bands
df['SMA20'] = df['Close'].rolling(20).mean()
df['BB_Upper'] = df['SMA20'] + 2 * df['Close'].rolling(20).std()
df['BB_Lower'] = df['SMA20'] - 2 * df['Close'].rolling(20).std()

# ---------- Step 4: Buy/Sell signals ----------
df['Signal'] = 'Hold'
df.loc[(df['MA50'] > df['MA200']) & (df['MA50'].shift(1) <= df['MA200'].shift(1)), 'Signal'] = 'Buy'
df.loc[(df['MA50'] < df['MA200']) & (df['MA50'].shift(1) >= df['MA200'].shift(1)), 'Signal'] = 'Sell'
df.loc[df['RSI'] < 30, 'Signal'] = 'Buy'
df.loc[df['RSI'] > 70, 'Signal'] = 'Sell'

# ---------- Step 5: Save strategy-ready CSV ----------
output_path = r"C:\TCSCVS\TCS_strategy_ready_with_signals.csv"
df.to_csv(output_path, index=False)
print(f"Strategy-ready CSV with signals saved at: {output_path}")

# ---------- Step 6: Plot chart ----------
# Remove NaNs for plotting
df_plot = df.dropna(subset=['Close','MA50','MA200','BB_Upper','BB_Lower'])

plt.figure(figsize=(14,7))
plt.plot(df_plot['Date'], df_plot['Close'], label='Close', color='blue')
plt.plot(df_plot['Date'], df_plot['MA50'], label='50-day MA', linestyle='--', color='green')
plt.plot(df_plot['Date'], df_plot['MA200'], label='200-day MA', linestyle='--', color='red')
plt.plot(df_plot['Date'], df_plot['BB_Upper'], label='Bollinger Upper', linestyle=':', color='orange')
plt.plot(df_plot['Date'], df_plot['BB_Lower'], label='Bollinger Lower', linestyle=':', color='orange')

# Plot Buy/Sell signals
buy_signals = df_plot[df_plot['Signal']=='Buy']
plt.scatter(buy_signals['Date'], buy_signals['Close'], marker='^', color='green', s=100, label='Buy Signal')

sell_signals = df_plot[df_plot['Signal']=='Sell']
plt.scatter(sell_signals['Date'], sell_signals['Close'], marker='v', color='red', s=100, label='Sell Signal')

plt.title("TCS Price with Technical Indicators and Buy/Sell Signals")
plt.xlabel("Date")
plt.ylabel("Price")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

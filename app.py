import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# --- Page title ---
st.title("Brent Crude Oil Prices Analysis")

# --- Load data ---
url = "https://datahub.io/core/oil-prices/r/brent-daily.csv"
data = pd.read_csv(url)

# Convert Date column
data['Date'] = pd.to_datetime(data['Date'])

# Filter for 2026
data = data[data['Date'] >= "2026-01-01"]

# Sort values
data = data.sort_values(by="Date")

# --- Create chart ---
fig, ax = plt.subplots(figsize=(12,6))

ax.plot(data['Date'], data['Price'], linewidth=2)

# --- Add vertical line (event) ---
conflict_date = pd.to_datetime("2026-03-01")
ax.axvline(conflict_date, linestyle='--')

# --- Styling ---
ax.set_title("Brent Crude Oil Prices Before and During Iran Conflict")
ax.set_xlabel("Date")
ax.set_ylabel("USD per Barrel")

ax.grid(True, linestyle='--', alpha=0.5)

# Clean look
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

# --- Show in Streamlit ---
st.pyplot(fig)
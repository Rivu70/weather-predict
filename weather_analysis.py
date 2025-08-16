import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("weather_data.csv")

# Convert 'Date' to datetime
df["Date"] = pd.to_datetime(df["Date"])

# 1. Basic Info
print("🔍 Dataset Preview:")
print(df.head(), "\n")

# 2. Average Temperature & Humidity
avg_temp = df["Temperature"].mean()
avg_hum = df["Humidity"].mean()
print(f"🌡️ Average Temperature: {avg_temp:.2f}°C")
print(f"💧 Average Humidity: {avg_hum:.2f}%\n")

# 3. Maximum and Minimum Temperatures
max_temp = df["Temperature"].max()
min_temp = df["Temperature"].min()
print(f"📈 Max Temperature: {max_temp}°C")
print(f"📉 Min Temperature: {min_temp}°C\n")

# 4. Plot Temperature Trend
plt.figure(figsize=(8,5))
plt.plot(df["Date"], df["Temperature"], marker='o', color='orange', label='Temperature')
plt.title("Temperature Trend Over Time")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

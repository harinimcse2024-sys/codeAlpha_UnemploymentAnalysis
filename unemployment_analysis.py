import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("Unemployment in India.csv")

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Display first 5 rows
print(df.head())

# Dataset information
print("\nDataset Info:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Convert Date column
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)

# Average unemployment rate by region
avg_unemployment = df.groupby('Region')['Estimated Unemployment Rate (%)'].mean()

print("\nAverage Unemployment Rate by Region:")
print(avg_unemployment.sort_values(ascending=False))

# Plot unemployment trend
plt.figure(figsize=(10,5))
sns.lineplot(x='Date', y='Estimated Unemployment Rate (%)', data=df)
plt.title("Unemployment Rate Trend in India")
plt.xticks(rotation=45)
plt.show()

# Covid Impact Analysis (2020)
covid_data = df[df['Date'].dt.year == 2020]

plt.figure(figsize=(10,5))
sns.lineplot(
    x='Date',
    y='Estimated Unemployment Rate (%)',
    data=covid_data
)
plt.title("Impact of COVID-19 on Unemployment Rate")
plt.xticks(rotation=45)
plt.show()
# CodeAlpha Internship - Task 2
# Unemployment Analysis with Python

import pandas as pd
import matplotlib.pyplot as plt


# --------------------------------------------------
# 1. Load Dataset
# --------------------------------------------------

df = pd.read_csv("Unemployment_Rate_upto_11_2020.csv")

print("First 5 rows:")
print(df.head())


# --------------------------------------------------
# 2. Clean Column Names
# --------------------------------------------------

df.columns = (
    df.columns
    .str.replace("\ufeff", "", regex=False)
    .str.strip()
)

print("\nColumn Names:")
print(df.columns.tolist())


# --------------------------------------------------
# 3. Dataset Information
# --------------------------------------------------

print("\nDataset Information:")
df.info()


# --------------------------------------------------
# 4. Check Missing Values
# --------------------------------------------------

print("\nMissing Values:")
print(df.isnull().sum())


# --------------------------------------------------
# 5. Find Important Columns
# --------------------------------------------------

date_column = next(
    col for col in df.columns
    if "date" in col.lower()
)

unemployment_column = next(
    col for col in df.columns
    if "unemployment" in col.lower()
    and "rate" in col.lower()
)

print("\nDate Column:", date_column)
print("Unemployment Rate Column:", unemployment_column)


# --------------------------------------------------
# 6. Convert Data Types
# --------------------------------------------------

df[date_column] = pd.to_datetime(
    df[date_column],
    dayfirst=True,
    errors="coerce"
)

df[unemployment_column] = pd.to_numeric(
    df[unemployment_column],
    errors="coerce"
)


# Remove rows with missing important values
df = df.dropna(
    subset=[date_column, unemployment_column]
)


# Sort data by date
df = df.sort_values(date_column)


# --------------------------------------------------
# 7. Statistical Summary
# --------------------------------------------------

print("\nStatistical Summary:")
print(df[unemployment_column].describe())


# --------------------------------------------------
# 8. Average Unemployment Rate
# --------------------------------------------------

average_unemployment = df[unemployment_column].mean()

print("\nAverage Unemployment Rate:")
print(f"{average_unemployment:.2f}%")


# --------------------------------------------------
# 9. Highest Unemployment Rate
# --------------------------------------------------

highest_rate = df[unemployment_column].max()

print("\nHighest Unemployment Rate:")
print(f"{highest_rate:.2f}%")


# --------------------------------------------------
# 10. Lowest Unemployment Rate
# --------------------------------------------------

lowest_rate = df[unemployment_column].min()

print("\nLowest Unemployment Rate:")
print(f"{lowest_rate:.2f}%")


# --------------------------------------------------
# 11. Monthly Unemployment Trend
# --------------------------------------------------

monthly_data = (
    df.groupby(date_column)[unemployment_column]
    .mean()
    .reset_index()
)

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_data[date_column],
    monthly_data[unemployment_column],
    marker="o"
)

plt.xlabel("Date")
plt.ylabel("Average Unemployment Rate (%)")
plt.title("Unemployment Rate Trend in India")

plt.xticks(rotation=45)
plt.tight_layout()

plt.show()


# --------------------------------------------------
# 12. COVID-19 Period Analysis
# --------------------------------------------------

covid_data = df[
    (df[date_column] >= "2020-03-01") &
    (df[date_column] <= "2020-06-30")
]

print("\nCOVID-19 Period Data:")
print(covid_data)


# --------------------------------------------------
# 13. COVID-19 Average Unemployment Rate
# --------------------------------------------------

covid_average = covid_data[unemployment_column].mean()

print("\nAverage Unemployment Rate During COVID-19:")
print(f"{covid_average:.2f}%")


# --------------------------------------------------
# 14. COVID-19 Trend
# --------------------------------------------------

covid_trend = (
    covid_data.groupby(date_column)[unemployment_column]
    .mean()
    .reset_index()
)

plt.figure(figsize=(12, 6))

plt.plot(
    covid_trend[date_column],
    covid_trend[unemployment_column],
    marker="o"
)

plt.xlabel("Date")
plt.ylabel("Average Unemployment Rate (%)")
plt.title("Unemployment Rate During COVID-19")

plt.xticks(rotation=45)
plt.tight_layout()

plt.show()


# --------------------------------------------------
# 15. Final Insights
# --------------------------------------------------

print("\n----- FINAL INSIGHTS -----")

print(
    f"Overall average unemployment rate: "
    f"{average_unemployment:.2f}%"
)

print(
    f"Highest recorded unemployment rate: "
    f"{highest_rate:.2f}%"
)

print(
    f"Lowest recorded unemployment rate: "
    f"{lowest_rate:.2f}%"
)

print(
    f"Average unemployment rate during COVID-19 period: "
    f"{covid_average:.2f}%"
)

print("\nTask 2 completed successfully!")
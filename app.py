pip install pandas matplotlib seaborn

Date,Country,Confirmed,Deaths,Recovered
2020-03-01,India,3,0,0
2020-03-02,India,5,0,0
2020-03-01,Italy,1700,34,83
2020-03-02,Italy,2036,52,149

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv("covid_19.csv")

# Basic info
print(df.head())
print(df.info())

# Convert Date column to datetime
df['Date'] = pd.to_datetime(df['Date'])

# Total cases country-wise
country_cases = df.groupby("Country")[["Confirmed", "Deaths", "Recovered"]].sum()
print(country_cases)

# Top 5 countries by confirmed cases
top5 = country_cases.sort_values(by="Confirmed", ascending=False).head(5)
print(top5)

# Plot confirmed cases
top5['Confirmed'].plot(kind='bar', color='orange')
plt.title("Top 5 Countries - Confirmed COVID-19 Cases")
plt.xlabel("Country")
plt.ylabel("Confirmed Cases")
plt.show()

# Death rate calculation
df['Death_Rate'] = (df['Deaths'] / df['Confirmed']) * 100
print(df[['Country', 'Death_Rate']].head())

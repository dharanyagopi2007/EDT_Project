import pandas as pd
df = pd.read_csv('Data set.csv')
print(df.head())
import pandas as pd

df = pd.read_csv("Data set.csv")

print("First 5 Rows:")
print(df.head())

print("\nShape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nDataset Info:")
df.info()

print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())
print("\nFirst 5 Rows:")
print(df.head())
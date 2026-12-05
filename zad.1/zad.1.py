import pandas as pd

# Wczytanie danych z pliku CSV
df = pd.read_csv("demografia.csv", sep=",", na_values=["NA", "n/a", "NaN", "."])

print(df)
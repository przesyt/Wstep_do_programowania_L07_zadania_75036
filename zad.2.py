import pandas as pd

df = pd.read_csv("demografia.csv", sep=",", na_values=["NA", "n/a", "NaN", "."])

# Wiersz z największą wartością w kolumnie 2022
indeks_max = df["2022"].idxmax()
kraj_max = df.loc[indeks_max, "KRAJE"]
wartosc_max = df.loc[indeks_max, "2022"]

print(f"Kraj z największym przyrostem naturalnym w 2022 roku to: {kraj_max}, {wartosc_max}")
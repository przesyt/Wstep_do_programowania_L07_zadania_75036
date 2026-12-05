import pandas as pd

df = pd.read_csv("demografia.csv", sep=",", na_values=["NA", "n/a", "NaN", "."])
df["KRAJE"] = df["KRAJE"].str.strip()

# Szukanie największej wartości w całej tabeli: rok, wiersz i kraj
df_bez_krajow = df.drop(columns=["KRAJE"])
max_przyrost = df_bez_krajow.max().max()
rok_max = df_bez_krajow.max().idxmax()
indeks_max = df_bez_krajow[rok_max].idxmax()
kraj_max = df.loc[indeks_max, "KRAJE"]

print(f"Największy przyrost ludności wyniósł {max_przyrost} i dotyczy kraju {kraj_max} w roku {rok_max}")
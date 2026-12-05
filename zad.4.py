import pandas as pd

dane_pracownikow = {
    "Nr ID": [1, 2, 3, 4, 5],
    "Imię": ["Anna", "Jan", "Katarzyna", "Tomasz", "Michał"],
    "Nazwisko": ["Kowalska", "Nowak", "Wiśniewska", "Kaczmarek", "Zieliński"],
    "Stanowisko": ["Manager", "Programista", "Konsultant", "Programista", "Manager"],
    "Wiek": [35, 28, 40, 30, 45],
    "Pensja": [8000, 4500, 6000, 5500, 7000]
}
df = pd.DataFrame(dane_pracownikow)
#print(df)

# a)
wynik_a = df[df["Pensja"] > 5000]
print("a) Pracownicy z pensją > 5000 PLN:")
print(wynik_a)

# b)
wynik_b = df.sort_values(by="Wiek")
print("b) Pracownicy posortowani według wieku:")
print(wynik_b)

# c)
wynik_c = df.groupby("Stanowisko")["Pensja"].mean()
print("c) Średnia pensja na stanowisku:")
print(wynik_c)

# d)
zmiany = pd.DataFrame({
    "Nr ID": [2, 4],
    "Nowe stanowisko": ["Starszy programista", "Kierownik zespołu"],
    "Nowa pensja": [5500, 6500]
})

wynik_d = pd.merge(df, zmiany, on="Nr ID", how="left")
print("d) Dane połączone ze zmianami stanowisk:")
print(wynik_d)

# e)
df.to_csv("dane_pracownikow.csv", index=False)
print("e) Zapisano plik dane_pracownikow.csv")

# f)
df_wczytany = pd.read_csv("dane_pracownikow.csv")
print("f) Dane wczytane z pliku CSV:")
print(df_wczytany)
print("Sprawdzenie:", df_wczytany.equals(df))
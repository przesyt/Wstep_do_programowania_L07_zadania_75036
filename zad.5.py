import pandas as pd

dane_studentow = {
    "Nr_albumu": [1, 2, 3, 4, 5],
    "Imię": ["Anna", "Jan", "Katarzyna", "Tomasz", "Michał"],
    "Nazwisko": ["Kowalska", "Nowak", "Wiśniewska", "Kaczmarek", "Zieliński"],
    "Ocena": [4.5, 3.0, 5.0, 4.0, 2.5],
    "Wiek": [22, 21, 24, 23, 25]
}
df = pd.DataFrame(dane_studentow)

# a)
wynik_a = df[df["Ocena"] > 4]
print("a) Studenci z oceną większą niż 4:")
print(wynik_a)

# b)
wynik_b = df.sort_values(by="Wiek")
print("b) Studenci posortowani według wieku:")
print(wynik_b)

# c)
wynik_c = df.groupby("Ocena")["Wiek"].mean()
print("c) Średni wiek dla każdej oceny:")
print(wynik_c)

# d)
poprawa = pd.DataFrame({
    "Nr_albumu": [2, 5],
    "Ocena_poprawa": [4.0, 3.5]
})

wynik_d = pd.merge(df, poprawa, on="Nr_albumu", how="left")
print("d) Pierwszy termin połączony z poprawą:")
print(wynik_d)

# e)
df.to_csv("dane_studentow.csv", index=False)
print("e) Zapisano plik dane_studentow.csv")

# f)
df_wczytany = pd.read_csv("dane_studentow.csv")
print("f) Dane wczytane z pliku CSV:")
print(df_wczytany)
print("Sprawdzenie:", df_wczytany.equals(df))

# g)
nowy_student = pd.DataFrame({
    "Nr_albumu": [6],
    "Imię": ["Ewa"],
    "Nazwisko": ["Mazur"],
    "Ocena": [5.0],
    "Wiek": [22]
})
df = pd.concat([df, nowy_student], ignore_index=True)
print("g) Dane po dodaniu nowego studenta:")
print(df)

# h)
wynik_h = df["Ocena"].unique()
print("h) Unikalne oceny:")
print(wynik_h)

# i)
wynik_i = (df["Ocena"] == 5).sum()
print("i) Liczba studentów z oceną 5:", wynik_i)
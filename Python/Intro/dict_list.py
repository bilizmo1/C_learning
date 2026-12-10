#lista [] 

A = [5,12,31,57,90]

for i in A: # elementy - value
    print(i)

for i in range(len(A)): # indeksach -> keys
    print(A[i])



# zbiór -- set -- nieuporządkowana kolekcja danych UNIKATOWYCH

maile_z_formularza = [
    "anna@gmail.com",
    "jan@wp.pl",
    "anna@gmail.com",  # duplikat
    "kasia@onet.pl",
    "jan@wp.pl"        # duplikat
]

unikalne_maile = set(maile_z_formularza)
print(unikalne_maile)

mail = "andrzej@gmail.com"
if mail in unikalne_maile:
    print("True")

unikalne_maile.add(mail)



#dict - dictionary 
# key: value 

vitals = {
    "HR": 88,
    "SpO2": 97,
    "temp": 36.6
}

print(vitals["HR"]) # wypisze 88 
print(vitals["temp"]) # wypisze 36.6

# chce dodac parametr: pressure -> 130

vitals["pressure"] = 130
# zmien wartosc Hr na 90

vitals["HR"] = 90

vitals["Hd"] = 90

print(vitals)


# pop

wartosc = vitals.pop("Hd")
print(wartosc)



# del 

del vitals["HR"]
print(vitals)

#del vitals["HR"]


# wypisz mi klucze w słowniku 

for key in vitals.keys():
    print(key)

# wypisz mi wartosci w słowniku 

for value in vitals.values():
    print(value)

# wypisz mi pary klucz: wartosc 
print("\n")
for key, value in vitals.items():
    print(f"{key}: {value}")




print("\n")

# ==========================================
# ZADANIE 1: Parametry życiowe pacjenta (SOR)
# ==========================================

parametry_zyciowe = {
    "tetno": 88,
    "SpO2": 97,
    "temp": 36.6
}

# 1. Dodaj nowy klucz "cisnienie_skurczowe" o wartości 135

parametry_zyciowe["cisnienie_skurczowe"] = 135

# 2. Zaktualizuj temperaturę ("temp") do 38.2

parametry_zyciowe["temp"] = 38.2

# 3. Wypisz tylko wartość saturacji tlenem ("SpO2")

print(parametry_zyciowe["SpO2"])

# 4. Wypisz cały zaktualizowany słownik parametry_zyciowe

print(parametry_zyciowe)
print("\n")

# ==========================================
# ZADANIE 2: Próby wątrobowe
# ==========================================

proby_watrobowe = {
    "ALT": 42,
    "AST": 35,
    "bilirubina": 1.1,
    "ALP": 95
}

# 1. Napisz pętlę, która wypisze nazwy wszystkich wykonanych badań (tylko klucze)

for key in proby_watrobowe.keys():
    print(key)

# 2. Napisz drugą pętlę, która wypisze tylko wyniki liczbowe (tylko wartości)

for value in proby_watrobowe.values():
    print(value)

# 3. Zaktualizuj wynik "ALT" na 58, a następnie wypisz go bezpośrednio używając jego klucza

proby_watrobowe["ALT"] = 58
print(proby_watrobowe["ALT"])

# ==========================================
# ZADANIE 3: Import danych z analizatora gazometrii
# ==========================================

surowa_gazometria = [
    ("pH", 7.38),
    ("pCO2", 41),
    ("pO2", 95),
    ("HCO3", 24)
]

# 1. Zamień listę surowa_gazometria na słownik o nazwie gazometria_slownik używając dict()

gazometria_slownik = dict(surowa_gazometria)
print(gazometria_slownik)
print(type(surowa_gazometria))
print(type(gazometria_slownik))

# 2. Dodaj nowy parametr "mleczany" o wartości 1.4 do słownika gazometria_slownik

gazometria_slownik["mleczany"] = 1.4

# 3. Zaktualizuj wartość dla "pCO2" na 46

gazometria_slownik["pCO2"] = 46

# 4. Użyj pętli, aby wypisać wszystkie wartości ze słownika gazometria_slownik

for key, value in gazometria_slownik.items():
    print(f"{key}, {value}")

# ==========================================
# ZADANIE 4: Morfologia krwi obwodowej
# ==========================================

morfologia = {
    "WBC": 7.5,
    "RBC": 4.8,
    "HGB": 13.2,
    "PLT": 250
}

# 1. Dodaj nowy parametr "HCT" o wartości 40.5

morfologia["HCT"] = 40.5

# 2. Zaktualizuj wartość "HGB" na 10.8

morfologia["HGB"] = 10.8

# 3. Wypisz tylko liczbę płytek krwi ("PLT")

print(morfologia["PLT"])

# 4. Wypisz wszystkie nazwy parametrów używając keys()

for key in morfologia.keys():
    print(key)

# 5. Wypisz cały zaktualizowany słownik

for key, value in morfologia.items():
    print(key, value)

# ==========================================
# ZADANIE 5: Dane demograficzne pacjenta
# ==========================================

pacjent = {
    "imie": "Anna",
    "wiek": 45,
    "waga": 68,
    "wzrost": 170
}

# 1. Dodaj nowy klucz "grupa_krwi" o wartości "A+"

pacjent["grupa_krwi"] = "A+"

# 2. Zaktualizuj wagę pacjenta do 70

pacjent["waga"] = 70

# 3. Wypisz imię i wiek pacjenta

print(pacjent["imie"], pacjent["wiek"])

# 4. Użyj pętli, aby wypisać wszystkie klucze

for key in pacjent.keys():
    print(key)

# 5. Użyj drugiej pętli, aby wypisać wszystkie wartości

for value in pacjent.values():
    print(value)

# ==========================================
# ZADANIE 6: Badania czynności nerek
# ==========================================

panel_nerkowy = {
    "kreatynina": 0.9,
    "mocznik": 32,
    "eGFR": 105
}

# 1. Dodaj "kwas_moczowy" o wartości 5.2

panel_nerkowy["kwas_moczowy"] = 5.2

# 2. Zaktualizuj "kreatynina" na 1.8

panel_nerkowy["kreatynina"] = 1.8

# 3. Zaktualizuj "eGFR" na 45

panel_nerkowy["eGFR"] = 45

# 4. Użyj pętli oraz items(), aby wypisać nazwę każdego
#    badania razem z jego wynikiem
# Oczekiwany format:
# kreatynina: 1.8
# mocznik: 32
# eGFR: 45
# kwas_moczowy: 5.2

for key, value in panel_nerkowy.items():
    print(f"{key}: {value}")
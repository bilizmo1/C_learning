# =========================================================
# ZADANIE 1 - POMIARY TEMPERATURY CIAŁA
# =========================================================
from itertools import count

#temperatury = [36.6, 37.2, 38.1, 36.9, 39.2]

# 1. Dodaj do listy nowy pomiar temperatury: 37.5.

#temperatury.append(37.5)

# 2. Zmień pierwszy pomiar na 36.8.

#temperatury[0] = 36.8

# 3. Wypisz ostatni element listy.

#print(f"Ostatni element to {temperatury[len(temperatury) - 1]}")

# 4. Wypisz wszystkie temperatury za pomocą pętli for.

#for i in temperatury:
#    print(i)

# 5. Wypisz wszystkie temperatury, korzystając z indeksów
#    oraz funkcji range() i len().

#for i in range(len(temperatury)):
#    print(temperatury[i])


# =========================================================
# ZADANIE 2 - LISTA ZLECONYCH BADAŃ
# =========================================================

badania = ["morfologia", "CRP", "TSH", "glukoza", "kreatynina"]

# 1. Dodaj do listy badanie "ALT".

#badania.append("ALT")

# 2. Dodaj do listy badanie "AST".

#badania.append("AST")

# 3. Usuń z listy badanie "TSH".

#badania.remove("TSH")

# 4. Sprawdź za pomocą operatora in, czy na liście
#    znajduje się badanie "CRP".

#if "CRP" in badania:
#    print("Tak")
#else:
#    print("Nie")

# 5. Wypisz liczbę wszystkich zleconych badań.

#print(badania)

# 6. Wypisz wszystkie badania za pomocą pętli for.

#for i in badania:
#    print(i)


# =========================================================
# ZADANIE 3 - UNIKATOWE NUMERY PACJENTÓW
# =========================================================

identyfikatory = [
    1001,
    1002,
    1003,
    1001,
    1004,
    1002,
    1005,
    1003
]

# 1. Zamień listę identyfikatory na zbiór o nazwie
#    unikatowi_pacjenci.

#unikatowi_pacjenci = set(identyfikatory)

# 2. Wypisz utworzony zbiór.

#print(unikatowi_pacjenci)

# 3. Wypisz liczbę wszystkich elementów pierwotnej listy.

#print(f"Wszystkich elementow listy jest {len(identyfikatory)}")

# 4. Wypisz liczbę unikatowych pacjentów.

#print(f"Liczba unikalnych pacjentow to {len(unikatowi_pacjenci)}")

# 5. Oblicz liczbę powtarzających się wpisów.



# 6. Dodaj do zbioru pacjenta o identyfikatorze 1006.

#unikatowi_pacjenci.add(1006)
#print(unikatowi_pacjenci)


# =========================================================
# ZADANIE 4 - ALERGIE PACJENTA
# =========================================================

alergie = {
    "penicylina",
    "lateks",
    "orzechy"
}

# 1. Dodaj do zbioru alergię na "nikiel".

#alergie.add("nikiel")

# 2. Dodaj ponownie alergię na "lateks".

#alergie.add("lateks")

# 3. Wypisz zbiór i sprawdź, czy lateks występuje
#    w nim więcej niż jeden raz.

#print(alergie) #Nie występuje

# 4. Sprawdź, czy pacjent ma alergię na "penicylina".
#    Jeżeli tak, wypisz "Alergia występuje".
#    W przeciwnym razie wypisz "Brak alergii w rejestrze".

#if "penicylina" in alergie:
#    print("Alergia wystepuje")
#else:
#    print("Brak alergi w rejestrze")

# 5. Usuń ze zbioru "orzechy".

#alergie.remove("orzechy")

# 6. Wypisz wszystkie pozostałe alergie za pomocą pętli.

#for i in alergie:
#    print(i)


# =========================================================
# ZADANIE 5 - PARAMETRY ŻYCIOWE PACJENTA
# =========================================================

parametry = {
    "HR": 92,
    "SpO2": 98,
    "temperatura": 37.1,
    "RR": 16
}

# 1. Dodaj klucz "cisnienie_skurczowe" o wartości 125.

#parametry["cisnienie_skurczowe"] = 125

# 2. Dodaj klucz "cisnienie_rozkurczowe" o wartości 80.

#parametry["cisnienie_rozkurczowe"] = 80

# 3. Zaktualizuj wartość "HR" na 105.

#parametry["HR"] = 105

# 4. Zaktualizuj temperaturę na 38.5.

#parametry["temperatura"] = 38.5

# 5. Wypisz wyłącznie wartość saturacji.

#print(f"Wartosc saturacji to {parametry['SpO2']}")

# 6. Wypisz wszystkie klucze za pomocą keys().

#print(parametry.keys())

# 7. Wypisz wszystkie wartości za pomocą values().

#print(parametry.values())

# 8. Wypisz wszystkie pary klucz-wartość za pomocą items().

#for key, values in parametry.items():
#    print(f"{key}: {values}")


# =========================================================
# ZADANIE 6 - PANEL TARCZYCOWY
# =========================================================

tarczyca = {
    "TSH": 4.8,
    "FT3": 3.2,
    "FT4": 1.1
}

# 1. Dodaj parametr "anty_TPO" o wartości 150.

#tarczyca["anty_TPO"] = 150

# 2. Dodaj parametr "anty_TG" o wartości 85.

#tarczyca["anty_TG"] = 85

# 3. Zaktualizuj wartość TSH na 5.6.

#tarczyca["TSG"] = 5.6

# 4. Usuń parametr "FT3" za pomocą del.

#del tarczyca["FT3"]

# 5. Usuń parametr "anty_TG" za pomocą pop(),
#    a usuniętą wartość zapisz w zmiennej.

#usunieta_wartosc = tarczyca.pop("anty_TG")

# 6. Wypisz usuniętą wartość.

#print(f"Usunieta wartosc to {usunieta_wartosc}")

# 7. Wypisz wszystkie pozostałe parametry i ich wartości.

#for key, value in tarczyca.items():
#    print(f"{key}: {value}")


# =========================================================
# ZADANIE 7 - IMPORT WYNIKÓW LABORATORYJNYCH
# =========================================================

wyniki_surowe = [
    ("glukoza", 95),
    ("cholesterol", 210),
    ("HDL", 55),
    ("LDL", 135),
    ("triglicerydy", 140)
]

# 1. Zamień listę wyniki_surowe na słownik
#    o nazwie lipidogram, korzystając z dict().

#lipidogram = dict(wyniki_surowe)

# 2. Wypisz typ danych przed konwersją.

#print(f"Typ danych przez konwersja to {type(wyniki_surowe)}")

# 3. Wypisz typ danych po konwersji.

#print(f"Typ danych po konwersju to {type(lipidogram)}")

# 4. Zaktualizuj wartość LDL na 120.

#lipidogram["LDL"] = 120

# 5. Dodaj parametr "non_HDL" o wartości 155.

#lipidogram["non_HDL"] = 155

# 6. Usuń parametr "glukoza".

#lipidogram.pop("glukoza")

# 7. Wypisz wszystkie parametry w formacie:
#
# cholesterol: 210
# HDL: 55
# LDL: 120
# triglicerydy: 140
# non_HDL: 155

#for key, value in lipidogram.items():
#    print(f"{key}: {value}")


# =========================================================
# ZADANIE 8 - REJESTR LEKÓW
# =========================================================

leki = {
    "paracetamol": 20,
    "ibuprofen": 15,
    "metformina": 30,
    "ramipryl": 10
}

# Wartości oznaczają liczbę tabletek w magazynie.

# 1. Dodaj lek "amlodypina" z liczbą 25 tabletek.

#leki["amlodypina"] = 25

# 2. Zwiększ liczbę tabletek paracetamolu o 10.

#leki["paracetamol"] += 10

# 3. Zmniejsz liczbę tabletek metforminy o 5.

#leki["metformina"] -= 5

# 4. Usuń ramipryl za pomocą pop().

#leki.pop("ramipryl")

# 5. Sprawdź, czy w słowniku znajduje się ibuprofen.

#if "ibuprofen" in leki:
#    print("Tak")
#else:
#    print("Nie")

# 6. Wypisz nazwy wszystkich dostępnych leków.

#for key in leki:
#    print(key)

# 7. Oblicz całkowitą liczbę tabletek w magazynie,
#    wykorzystując pętlę for oraz values().

#suma = 0
#for liczba_tabletek in leki.values():
#    suma += liczba_tabletek
#print(f"Suma wynosi = {suma}")


# =========================================================
# ZADANIE 9 - DANE ANTROPOMETRYCZNE PACJENTA
# =========================================================

pacjent = {
    "imie": "Adam",
    "wiek": 42,
    "waga": 85,
    "wzrost": 180
}

# 1. Dodaj klucz "grupa_krwi" o wartości "0+".

#pacjent["grupa_krwi"] = "0+"

# 2. Zaktualizuj wagę pacjenta na 82 kg.

#pacjent["waga"] = 82

# 3. Oblicz BMI pacjenta.
#
# Wzór:
# BMI = masa ciała [kg] / wzrost [m] ** 2
#
# Pamiętaj o zamianie centymetrów na metry.

#BMI = pacjent["waga"] / (pacjent["wzrost"] / 100) ** 2

# 4. Dodaj obliczoną wartość BMI do słownika
#    pod kluczem "BMI".

#pacjent["BMI"] = BMI

# 5. Zaokrąglij BMI do dwóch miejsc po przecinku.

#pacjent["BMI"] = round(BMI, 2)

# 6. Wypisz wszystkie dane pacjenta za pomocą items().

#for key, value in pacjent.items():
#    print(f"{key}: {value}")


# =========================================================
# ZADANIE 10 - ANALIZA POMIARÓW GLIKEMII
# =========================================================

glikemia = [85, 92, 110, 125, 68, 98, 135, 72, 65, 105]

# Na potrzeby zadania przyjmij uproszczone przedziały:
#
# poniżej 70 mg/dl       - wartość niska
# od 70 do 99 mg/dl     - wartość prawidłowa
# 100 mg/dl i więcej    - wartość podwyższona
#
# Są to progi dydaktyczne, a nie samodzielne kryteria
# rozpoznania cukrzycy.

# 1. Dodaj do listy pomiar 115.

#glikemia.append(115)

# 2. Utwórz trzy puste listy:
#    - niska_glikemia
#    - prawidlowa_glikemia
#    - podwyzszona_glikemia

#niska_glikemia = []
#prawidlowa_glikemia = []
#podwyzszona_glikemia = []

# 3. Za pomocą pętli for oraz instrukcji if/elif/else
#    przyporządkuj pomiary do odpowiednich list.

#for i in glikemia:
#    if i < 70:
#        niska_glikemia.append(i)
#    elif 70 <= i < 99:
#        prawidlowa_glikemia.append(i)
#    else:
#        podwyzszona_glikemia.append(i)

# 4. Wypisz wszystkie trzy listy.

#print(f"Niska glikrmia: {niska_glikemia}")
#print(f"Prawidlowa glikemia: {prawidlowa_glikemia}")
#print(f"Podwyzszona glikemia: {podwyzszona_glikemia}")

# 5. Wypisz liczbę pomiarów w każdej kategorii.

#print(f"Ilosc pomiarow w niskiej glikemii: {len(niska_glikemia)}")
#print(f"Ilosc pomiarow w prawidlowej glikemii: {len(prawidlowa_glikemia)}")
#print(f"Ilosc pomiarow w podwyzszonej glikemii: {len(podwyzszona_glikemia)}")

# 6. Oblicz średnią wszystkich pomiarów za pomocą pętli.

#suma = 0
#for i in glikemia:
#    suma += i
#srednia = suma / len(glikemia)
#print(f"Srednia wynosi: {round(srednia, 2)}")


# =========================================================
# ZADANIE 11 - ANALIZA TEMPERATUR PACJENTÓW
# =========================================================

temperatury_pacjentow = {
    "P001": 36.6,
    "P002": 38.5,
    "P003": 37.2,
    "P004": 39.1,
    "P005": 36.8,
    "P006": 38.2,
    "P007": 37.0
}

# Na potrzeby zadania przyjmij, że gorączka
# oznacza temperaturę >= 38.0 stopni Celsjusza.

# 1. Dodaj pacjenta "P008" z temperaturą 38.7.

#temperatury_pacjentow["P008"] = 38.7

# 2. Zaktualizuj temperaturę pacjenta "P003" na 38.1.

#temperatury_pacjentow["P003"] = 38.1

# 3. Utwórz pustą listę pacjenci_z_goraczka.

#pacjenci_z_goraczka = []

# 4. Za pomocą items() oraz instrukcji if znajdź
#    wszystkich pacjentów z gorączką.

#for key, value in temperatury_pacjentow.items():
#    if value >= 38:
#        print(f"{key}: {value}")

# 5. Dodaj identyfikatory tych pacjentów do listy
#    pacjenci_z_goraczka.

#for key, value in temperatury_pacjentow.items():
#    if value >= 38:
#        pacjenci_z_goraczka.append(key)

# 6. Wypisz listę pacjentów z gorączką.

#print(f"Pacjenci z goraczka to: {pacjenci_z_goraczka}")

# 7. Oblicz, jaki procent wszystkich pacjentów
#    ma gorączkę.

#procent_z_goraczka = (len(pacjenci_z_goraczka) / len(temperatury_pacjentow)) * 100
#print(f"Osob z goraczka jest: {procent_z_goraczka}%")


# =========================================================
# ZADANIE 12 - MAGAZYN KRWI
# =========================================================

bank_krwi = {
    "A+": 15,
    "A-": 5,
    "B+": 12,
    "B-": 3,
    "AB+": 8,
    "AB-": 2,
    "0+": 20,
    "0-": 4
}

# Wartości oznaczają liczbę dostępnych jednostek krwi.

# 1. Zwiększ liczbę jednostek krwi "0+" o 5.

#bank_krwi["0+"] += 5

# 2. Zmniejsz liczbę jednostek krwi "A+" o 3.

#bank_krwi["A+"] -= 3

# 3. Oblicz całkowitą liczbę jednostek krwi.

#print(f"Calkowita liczba jednostek krwi to: {sum(bank_krwi.values())}")

# 4. Utwórz pusty zbiór o nazwie niski_stan.

#niski_stan = set()

# 5. Za pomocą items() oraz instrukcji if znajdź
#    wszystkie grupy krwi, których stan jest mniejszy
#    niż 5 jednostek.

#for key, value in bank_krwi.items():
#    if value < 5:
#        print(f"{key}: {value}")

# 6. Dodaj te grupy krwi do zbioru niski_stan.

#for key, value in bank_krwi.items():
#    if value < 5:
#        niski_stan.add(key)

# 7. Wypisz wszystkie grupy krwi wymagające uzupełnienia.

#print(f"Wszystkie grupy wymagajace uzupelnienia to: {niski_stan}")

# 8. Znajdź grupę krwi o największej liczbie jednostek.
#    Wykorzystaj pętlę for oraz instrukcję if.

#max = bank_krwi["A+"]
#for key, value in bank_krwi.items():
#    if value > max:
#        max = value

#        nazwa_max_grupy_krwi = key
#print(f"Najwieksza ilosc jednostek to: {nazwa_max_grupy_krwi}")


# =========================================================
# ZADANIE 13 - PORÓWNANIE LIST ZLECONYCH BADAŃ
# =========================================================

badania_zlecone = [
    "morfologia",
    "CRP",
    "TSH",
    "glukoza",
    "ALT",
    "AST",
    "kreatynina"
]

badania_wykonane = [
    "morfologia",
    "CRP",
    "glukoza",
    "ALT",
    "ALT",
    "CRP"
]

# 1. Zamień obie listy na zbiory.

#badania_zlecone = set(badania_zlecone)
#badania_wykonane = set(badania_wykonane)

# 2. Wypisz liczbę unikatowych wykonanych badań.

#print(f"Unikalne wykonane badania to: {badania_wykonane}")

# 3. Utwórz pustą listę brakujace_badania.

#brakujace_badania = []

# 4. Za pomocą pętli for oraz operatora not in sprawdź,
#    które zlecone badania nie zostały jeszcze wykonane.

#for i in badania_zlecone:
#    if i not in badania_wykonane:
#        print(i)

# 5. Dodaj brakujące badania do listy brakujace_badania.

#for i in badania_zlecone:
#    if i not in badania_wykonane:
#        brakujace_badania.append(i)

# 6. Wypisz wszystkie brakujące badania.

#print(f"Brakujace badania to: {brakujace_badania}")

# 7. Oblicz procent wykonanych zleconych badań.

#wykonane_ze_zleconych = badania_wykonane & badania_zlecone
#procent_wykonanych_ze_zleconych = (len(wykonane_ze_zleconych) / len(badania_zlecone)) * 100
#print(f"Wykonanych badan ze zleconych jest {round(procent_wykonanych_ze_zleconych, 2)}%")

# 8. Dodaj badanie "TSH" do zbioru wykonanych badań.

#badania_wykonane.add("TSH")

# 9. Ponownie oblicz procent wykonanych badań.

#wykonane_ze_zleconych = badania_wykonane & badania_zlecone
#procent_wykonanych_ze_zleconych = (len(wykonane_ze_zleconych) / len(badania_zlecone)) * 100
#print(f"Wykonanych badan ze zleconych jest {round(procent_wykonanych_ze_zleconych, 2)}%")

# =========================================================
# ZADANIE 14 - CZĘSTOŚĆ WYSTĘPOWANIA ROZPOZNAŃ
# =========================================================

rozpoznania = [
    "nadcisnienie",
    "cukrzyca",
    "astma",
    "nadcisnienie",
    "cukrzyca",
    "nadcisnienie",
    "POChP",
    "astma",
    "cukrzyca",
    "nadcisnienie",
    "POChP",
    "astma"
]

# 1. Utwórz zbiór zawierający wszystkie unikatowe
#    rozpoznania.

unikalne_rozpoznania = set(rozpoznania)

# 2. Wypisz liczbę różnych rozpoznań.

print(f"Ilosc roznych rozpoznan wynosi: {len(unikalne_rozpoznania)}")

# 3. Utwórz pusty słownik o nazwie statystyka.

statystyka = {}

# 4. Za pomocą pętli for przejdź przez listę rozpoznania.
#
#    Jeżeli rozpoznanie nie znajduje się w słowniku,
#    dodaj je jako klucz o wartości 1.
#
#    Jeżeli rozpoznanie już znajduje się w słowniku,
#    zwiększ jego wartość o 1.

for i in rozpoznania:
    if i not in statystyka:
        statystyka[i] = 1
    else:
        statystyka[i] += 1

# 5. Wypisz cały słownik statystyka.
print(statystyka)

# 6. Wypisz wszystkie rozpoznania wraz z ich liczebnością
#    za pomocą items().

for key, value in statystyka.items():
    print(f"{key}: {value}")

# 7. Znajdź najczęściej występujące rozpoznanie,
#    wykorzystując pętlę for oraz instrukcję if.

maksimum = 0
rozpoznanie_najcz = None # zmienna pusta

for rozpozanie, ilosc in statystyka.items(): # nadcisnienie : 2 -> astma : 5 
    if ilosc > maksimum:
        maksimum = ilosc
        rozpoznanie_najcz = rozpozanie
print(f"Najczesciej wystepujace rozpoznanie to {rozpoznanie_najcz}")

# 8. Oblicz procentowy udział każdego rozpoznania
#    wśród wszystkich wpisów.
#
# Oczekiwany format:
#
# nadcisnienie: 33.33%.     5.  -> 5/13 * 100 
# cukrzyca: 25.0%.          3
# astma: 25.0%              3
# POChP: 16.67%             2

for rozpoznanie, ilosc in statystyka.items():
    procent = (ilosc / len(rozpoznania)) * 100
    print(f"{rozpozanie}: {round(procent, 2)}")

# =========================================================
# ZADANIE 15 - SYSTEM REJESTRACJI PACJENTÓW
# =========================================================

rejestr_pacjentow = {
    "P001": {
        "imie": "Anna",
        "wiek": 45,
        "temperatura": 36.6
    },
    "P002": {
        "imie": "Jan",
        "wiek": 67,
        "temperatura": 38.5
    },
    "P003": {
        "imie": "Kasia",
        "wiek": 28,
        "temperatura": 37.2
    },
    "P004": {
        "imie": "Adam",
        "wiek": 72,
        "temperatura": 39.1
    },
    "P005": {
        "imie": "Maria",
        "wiek": 58,
        "temperatura": 36.8
    }
}

# Jest to słownik zagnieżdżony, czyli słownik,
# którego wartościami są inne słowniki.
#
# Przykład odczytu danych:
# rejestr_pacjentow["P001"]["imie"]

# 1. Wypisz imię pacjenta "P002".

#print(f"Imie pacjenta 'P002': {rejestr_pacjentow["P002"]["imie"]}")

# 2. Wypisz wiek pacjenta "P004".

#print(f"Wiek pacjenta 'P004': {rejestr_pacjentow["P004"]["wiek"]}")

# 3. Zaktualizuj temperaturę pacjenta "P003" na 38.2.

#rejestr_pacjentow["P003"]["temperatura"] = 38.2

# 4. Dodaj pacjenta "P006" z następującymi danymi:
#    imie: Piotr
#    wiek: 35
#    temperatura: 37.8

#rejestr_pacjentow["P006"] = {"imie": "Piotr", "wiek": 35, "temperatura": 37.8}

# 5. Dodaj pacjentowi "P001" nowy parametr
#    "grupa_krwi" o wartości "A+".

#rejestr_pacjentow["P001"]["grupa_krwi"] = "A+"

# 6. Usuń pacjenta "P005" z rejestru.

#del rejestr_pacjentow["P005"]

# 7. Za pomocą items() wypisz identyfikator, imię,
#    wiek i temperaturę każdego pacjenta.
#
# Oczekiwany format:
# P001: Anna, 45 lat, 36.6 C

#for key, value in rejestr_pacjentow.items():
#    print(f"{key}: {value}")

# 8. Utwórz pustą listę pacjenci_z_goraczka.

#pacjenci_z_goraczka = []

# 9. Dodaj do tej listy imiona wszystkich pacjentów,
#    których temperatura wynosi co najmniej 38.0.

#for key, value in rejestr_pacjentow.items():
#    if value["temperatura"] >= 38:
#        pacjenci_z_goraczka.append(value)

# 10. Utwórz pustą listę seniorzy.

#seniorzy = []

# 11. Dodaj do tej listy imiona wszystkich pacjentów
#     w wieku co najmniej 65 lat.

#for key, value in rejestr_pacjentow.items():
#    if value["wiek"] >= 65:
#        seniorzy.append(value)

# 12. Oblicz średni wiek wszystkich pacjentów.

#suma = 0
#for key, value in rejestr_pacjentow.items():
#    suma += value["wiek"]
#sredni_wiek = suma / len(rejestr_pacjentow)
#print(f"Sredni wiek to {sredni_wiek}")

# 13. Oblicz średnią temperaturę wszystkich pacjentów.

#suma = 0
#for key, value in rejestr_pacjentow.items():
#    suma += value["temperatura"]
#srednia_temperatura = suma / len(rejestr_pacjentow)
#print(f"Srednia temperatura to {srednia_temperatura}")

# 14. Znajdź najstarszego pacjenta.

#najstarszy_wiek = 0
#for key, value in rejestr_pacjentow.items():
#    if value["wiek"] > najstarszy_wiek:
#        najstarszy_wiek = value["wiek"]
#        najstarszy_pacjent = value
#print(f"Najstarszy pacjent to: {najstarszy_pacjent}")

# 15. Znajdź pacjenta z najwyższą temperaturą.

#najwieksza_temperatura = 0
#for key, value in rejestr_pacjentow.items():
#    if value["temperatura"] > najwieksza_temperatura:
#        najwieksza_temperatura = value["temperatura"]
#        pacjent_z_najwieksza_temperatura = value
#print(f"Pacjent z najwieksza temperatura to: {pacjent_z_najwieksza_temperatura}")

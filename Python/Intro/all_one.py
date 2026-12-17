
# =========================================================
# ZADANIE 1 - ZAMIANA POWTÓRZEŃ PIERWSZEGO ZNAKU
# =========================================================

napis = "KOKS"

# 1. Wypisz pierwszy znak napisu.

print(napis[0])

# 2. Wypisz ostatni znak napisu na dwa sposoby.

print(napis[len(napis) - 1], napis[-1])

# 3. Wypisz długość napisu.

print(len(napis))

# 4. Wypisz cały napis z wyjątkiem pierwszego znaku.

print(napis[1:])

# 5. Wypisz cały napis z wyjątkiem ostatniego znaku.

print(napis[:-1])

# 6. Wypisz napis w odwrotnej kolejności. # [start:stop:krok]

print(napis[::-1])

# 7. Wypisz wszystkie znaki za pomocą pętli for.

for znak in napis:
    print(znak)

# 8. Wypisz indeks oraz odpowiadający mu znak,
#    korzystając z range() i len().

for znak in range(0, len(napis), 1): # (x) - domsylnie od zera do x co 1 -> (a,b,krok)
    print(f"Indeks: {znak}, znak: {napis[znak]}")

# 9. Policz, ile razy występuje litera "K",
#    korzystając z metody count().

print(napis.count("K"))

# 10. Zamień wszystkie wystąpienia litery "K"
#     na znak "$", korzystając z replace().

print(napis.replace("K", "$"))

# 11. Zapisz pierwszy znak napisu w zmiennej pierwszy,
#     a pozostałą część w zmiennej reszta.

pierwszy = napis[0]
reszta = napis[1:]

# 12. Zamień wszystkie wystąpienia pierwszego znaku
#     w zmiennej reszta na znak "$".

reszta_zmieniona = reszta.replace(pierwszy, "$")

# 13. Połącz pierwszy znak ze zmodyfikowaną resztą.
#
# Oczekiwany wynik:
# KOKS -> KO$S

print(pierwszy + reszta_zmieniona)

# 14. ZADANIE Z KOLOKWIUM
#
# Napisz funkcję zamien_znaki(napis), która zamienia
# wszystkie wystąpienia pierwszego znaku napisu
# na znak "$", z wyjątkiem pierwszego wystąpienia.
#
# Uwzględnij możliwość otrzymania pustego napisu.

# KOKS
# pierwszy = K
# KO$S

# "" -> ""

def zamien_znaki(napis):
    if napis == "":
        return napis
    pierwszy_znak = napis[0]
    reszta = napis[1:].replace(pierwszy_znak, "$")
    return pierwszy_znak + reszta

# 15. Przetestuj funkcję dla poniższych danych.
#
# "KOKS"     -> "KO$S"
# "ABACADA"  -> "AB$C$D$"
# "AAAA"     -> "A$$$"
# "PYTHON"   -> "PYTHON"
# ""         -> ""

napis = input("Podaj napis: ")
wynik = zamien_znaki(napis)
print(wynik)

# 16. DODATKOWE
#
# Rozwiąż zadanie bez używametody replace().
# Wykorzystaj pętlę for oraz instrukcję if/else.



# =========================================================
# ZADANIE 2 - ANAGRAMY I CZĘSTOTLIWOŚĆ LITER
# =========================================================

slowo_a = "czarny"
slowo_b = "narcyz"

# Anagram to napis utworzony przez zmianę kolejności
# liter innego napisu.
#
# Każda litera musi występować tyle samo razy.
#
# Przykłady:
# kot - tok
# roma - amor
# czarny - narcyz


# 1. Wypisz długość obu napisów.

print(f"Dlugosc pierwszego napisu to: {len(slowo_a)}, a drugiego to: {len(slowo_b)}")

# 2. Sprawdź, czy oba napisy mają taką samą długość.
#    Wykorzystaj instrukcję if/else.

if len(slowo_a) == len(slowo_b):
   print("True")
else:
   print("False")

# 3. Zamień oba napisy na listy znaków.
#    Nazwij je lista_a oraz lista_b.

lista_a = list(slowo_a)
lista_b = list(slowo_b)

# 4. Posortuj obie listy za pomocą sort().

lista_a.sort()
lista_b.sort()

# znak = "a"
# print(ord(znak))
# print(ord("J"))
# words = ["banan", "Jabłko", "ananas", "2", "10", "żuk"]
# print(sorted(words))

# 5. Sprawdź, czy posortowane listy są identyczne.
#
# Jeżeli tak, wypisz "Anagram".
# W przeciwnym razie wypisz "Brak anagramu".

if lista_a == lista_b:
   print("Anagram")
else:
   print("Brak anagramu")

# 6. Posortuj oba napisy bezpośrednio
#    za pomocą funkcji sorted().

print(sorted(slowo_a))
print(sorted(slowo_b))

# 7. ZADANIE Z KOLOKWIUM
#
# Napisz funkcję anagram(a, b), która sprawdza,
# czy dwa napisy są anagramami.
#
# Funkcja powinna zwracać True lub False.

def anagram(a, b):
    a = sorted(a)
    b = sorted(b)
    if a == b:
        return True
    else:
        return False

# 8. Przetestuj funkcję dla poniższych danych.
#
# "kot", "tok"           -> True
# "czarny", "narcyz"     -> True
# "python", "java"       -> False
# "aab", "abb"           -> False

a = input("Podaj a: ")
b = input("Podaj b: ")
wynik = anagram(a, b)
print(wynik)

# 9. Zmodyfikuj funkcję tak, aby ignorowała
#    wielkość liter oraz spacje.
#
# Przykłady:
# "Kot", "TOK"           -> True
# "A mor", "ROMA"        -> True

# replace 
# lower()

def zmod(a ,b):
    a_zmod = a.replace(" ", "").lower()
    b_zmod = b.replace(" ", "").lower()
    a_zmod = sorted(a_zmod)
    b_zmod = sorted(b_zmod)
    if a_zmod == b_zmod:
        return True
    else:
        return False

wynik = zmod(a, b)
print(wynik)

# 10. Zamień poniższe napisy na zbiory.

#a = "aab" # {a,b}
#b = "abb" # {a,b}

zbior_a = set(a)
zbior_b = set(b)

# 11. Porównaj oba zbiory.
#     Wyjaśnij, dlaczego samo wykorzystanie set()
#     nie wystarczy do sprawdzenia anagramu.

if zbior_a == zbior_b:
   print("True")
else:
   print("False")

# 12. Utwórz pusty słownik czestotliwosc.

tekst = "BANANA"

czestotliwosc = {}


# 13. Za pomocą pętli for policz liczbę wystąpień
#     każdej litery w napisie.
#
# Jeżeli litera znajduje się już w słowniku,
# zwiększ jej wartość o 1.
#
# W przeciwnym razie dodaj nowy klucz o wartości 1.

for litera in tekst:
    if litera in czestotliwosc:
        czestotliwosc[litera] += 1
    else:
        czestotliwosc[litera] = 1

# 14. Wypisz cały słownik.
#
# Oczekiwany wynik:
# {"B": 1, "A": 3, "N": 2}

print(czestotliwosc)

# 15. Wypisz każdą literę wraz z liczbą wystąpień,
#     korzystając z items().
#
# Oczekiwany format:
# B: 1
# A: 3
# N: 2

for litera, ilosc in czestotliwosc.items():
    print(f"{litera}: {ilosc}")

# 16. DODATKOWE
#
# Napisz funkcję anagram_slownik(a, b),
# która sprawdza anagramy bez używania
# sorted() oraz sort().
#
# Wykorzystaj dwa słowniki przechowujące
# częstotliwość występowania liter.



# =========================================================
# ZADANIE 3 - WYSZUKIWANIE FRAGMENTÓW TEKSTU
# =========================================================

zdanie = "miał zły dzień ale wynik był nie taki słaby jak sądził"

# 1. Wypisz liczbę wszystkich znaków w zdaniu.

print(f"Wszystkich znakow jest: {len(zdanie)}")

# 2. Sprawdź za pomocą operatora in,
#    czy w zdaniu znajduje się fragment "nie".

if "nie" in zdanie:
    print("True")
else:
    print("False")

# 3. Sprawdź, czy w zdaniu znajduje się
#    fragment "zły" lub "złym".

if "zły" or "złym" in zdanie:
    print("True")
else:
    print("False")

# 4. Znajdź indeks pierwszego wystąpienia fragmentu
#    "nie" za pomocą find().
#
# Zapisz wynik w zmiennej poczatek.

poczatek = zdanie.find("nie")
print(f"Indeks pierwszego wystapienia to: {poczatek}")

# 5. Znajdź indeks pierwszego wystąpienia fragmentu
#    "słaby" za pomocą find().
#
# Zapisz wynik w zmiennej koniec.

koniec = zdanie.find("słaby")
print(f"Indeks pierwszego wystapienia to {koniec}")

# 6. Sprawdź, jaką wartość zwraca find(),
#    jeżeli szukany fragment nie występuje.
#
# Wyszukaj fragment "komputer".

print(f"Jesli wartosc nie wystepuje to find() zwraca {zdanie.find('komputer')}")

# 7. Za pomocą slicingu wypisz fragment
#    od "nie" do "słaby" włącznie.
#
# Oczekiwany wynik:
# "nie taki słaby"

print(zdanie[poczatek:koniec + len("słaby")])

# 8. Zamień znaleziony fragment na słowo "dobry".
#
# Oczekiwany wynik:
# "miał zły dzień ale wynik był dobry jak sądził"

print(zdanie.replace("słaby", "dobry"))

# 9. Podziel zdanie na listę słów za pomocą split().
#    Zapisz wynik w zmiennej slowa.

slowa = zdanie.split()
print(slowa)

# 10. Wypisz każde słowo i odpowiadający mu indeks.

for indeks, slowo in enumerate(slowa):
    print(f"{indeks} = {slowo}")

# 11. Znajdź indeks słowa "nie" w liście.
#     Zapisz go w zmiennej i.

i = slowa.index("nie")
print(f"Indeks slowa 'nie' to: {i}")

# 12. Znajdź indeks słowa "słaby",
#     które występuje po słowie "nie".
#
# Zapisz go w zmiennej j.

j = slowa.index("słaby", i)
print(f"Indeks slowa 'slaby' to: {j}")

# 13. Wypisz wszystkie słowa przed słowem "nie".

print(zdanie[:zdanie.index("nie")])

# 14. Wypisz wszystkie słowa po słowie "słaby".

print(zdanie[zdanie.index("słaby") + len("słaby"):])

# 15. Utwórz nową listę zawierającą:
#     - słowa przed "nie",
#     - słowo "dobry",
#     - słowa po "słaby".

nowa_lista = zdanie[:zdanie.index("nie")] + "dobry" + zdanie[zdanie.index("słaby") + len("słaby"):]
print(nowa_lista)

# 16. Zamień listę na napis za pomocą join().
#     Poszczególne słowa oddziel pojedynczą spacją.

napis = "".join(nowa_lista)
print(f"{napis}, {type(napis)}")

# 17. ZADANIE Z KOLOKWIUM
#
# Napisz funkcję popraw_zdanie(zdanie),
# która wyszukuje słowa "nie" oraz "słaby".
#
# Jeżeli w zdaniu występuje słowo "zły" lub "złym",
# zastąp fragment od "nie" do późniejszego "słaby"
# słowem "dobry".
#
# Jeżeli warunki nie są spełnione,
# zwróć oryginalny napis.
#
# Przyjmujemy zdania bez interpunkcji,
# zapisane małymi literami.

def popraw_zdanie(zdanie):
    zdanie = zdanie.lower()
    indeks_nie = zdanie.find("nie")
    indeks_slaby = zdanie.find("słaby")
    if ("nie" and "słaby") and ("zły" or "złym") in zdanie and indeks_nie < indeks_slaby:
        return zdanie.replace(zdanie[zdanie.find("nie"):zdanie.find("słaby") + len("słaby")], "dobry")
    else:
        return zdanie

# 18. Przetestuj funkcję dla poniższych danych.
#
# "zły wynik nie był słaby"
# Oczekiwany wynik: "zły wynik dobry"
#
# "film nie był słaby"
# Oczekiwany wynik: "film nie był słaby"
#
# "zły film"
# Oczekiwany wynik: "zły film"
#
# "zły słaby nie"
# Oczekiwany wynik: "zły słaby nie"

zdanie = input("Podaj zdanie: ")
wynik = popraw_zdanie(zdanie)
print(wynik)

# =========================================================
# ZADANIE 4 - DODAWANIE ELEMENTÓW DO LISTY
# =========================================================

liczby = [10, 20, 30, 40]
element = 50

# 1. Wypisz pierwszy i ostatni element listy.

print(f"Pierwszy element listy to: {liczby[0]} a ostatni to {liczby[len(liczby) - 1]}")

# 2. Wypisz długość listy.

print(f"Dlugosc listy to: {len(liczby)}")

# 3. Utwórz kopię listy za pomocą copy().
#    Nazwij ją kopia.

kopia = liczby.copy()
print(f"Kopia: {kopia}")

# 4. Dodaj do kopii element 50 za pomocą append().

kopia.append(element)
print(f"Kopia cd: {kopia}")

# 5. Dodaj element do listy bez używania append(),
#    korzystając z operatora +.
#
# Zapisz wynik w zmiennej nowa_lista.

nowa_lista = liczby + [element]
print(f"Nowa lista: {nowa_lista}")

# 6. Wyjaśnij, dlaczego poniższy zapis jest błędny.
#
# liczby = liczby + 50

print("TypeError: can only concatenate list (not 'int') to list --> ponieważ łączy on tylko listy")

# 7. Utwórz ponownie kopię pierwotnej listy.
#    Dodaj element do kopii za pomocą +=.

nowa_kopia = liczby.copy()
nowa_kopia += [element]
print(f"Nowa kopia: {nowa_kopia}")

# 8. Utwórz ponownie kopię pierwotnej listy.
#    Dodaj element na jej koniec za pomocą insert().

druga_nowa_kopia = liczby.copy()
druga_nowa_kopia.insert(len(druga_nowa_kopia), element)
print(f"Druga nowa kopia: {druga_nowa_kopia}")

# 9. Utwórz ponownie kopię pierwotnej listy.
#    Dodaj element za pomocą extend().

trzecia_nowa_kopia = liczby.copy()
trzecia_nowa_kopia.extend([element])
print(f"Trzecia nowa kopia: {trzecia_nowa_kopia}")

# 10. Utwórz ponownie kopię pierwotnej listy.
#     Dodaj element na jej koniec za pomocą slicingu.

czwarta_nowa_kopia = liczby.copy()
czwarta_nowa_kopia[len(czwarta_nowa_kopia):] = [element]
print(f"Czwarta nowa kopia: {czwarta_nowa_kopia}")

# 11. ZADANIE Z KOLOKWIUM
#
# Napisz funkcję dodaj_element(lista, element),
# która dodaje element na koniec przekazanej listy
# bez używania append().
#
# Funkcja powinna zwracać zmodyfikowaną listę.

def dodaj_element(lista, element):
    lista.insert(len(lista), element) #Nie wiem czy chodzilo o dodanie za pomoca innej funkcji czy manualnie
    return lista

# 12. Przetestuj funkcję dla poniższych danych.
#
# [1, 2, 3], 4       -> [1, 2, 3, 4]
# [], 10             -> [10]
# ["A", "B"], "C"    -> ["A", "B", "C"]

lista = input("Podaj liste: ").split()
lista = list(lista)
element = input("Podaj element: ")
wynik = dodaj_element(lista, element)
print(wynik)

# 13. DODATKOWE
#
# Wstaw liczbę 100 pod indeks 2,
# bez używania insert().

A = [10, 20, 30, 40]

# Oczekiwany wynik:
# [10, 20, 100, 30, 40]

A[2:2] = [100]
print(f"Po dodaniu wartosci: {A}")

# 14. DODATKOWE
#
# Z listy uzyskanej w poprzednim podpunkcie
# usuń element o indeksie 2 bez używania
# remove(), pop() oraz del.
#
# Oczekiwany wynik:
# [10, 20, 30, 40]

A[2:3] = []
print(f"Po usunieciu wartosci: {A}")

# =========================================================
# ZADANIE 5 - PĘTLE ZAGNIEŻDŻONE
# =========================================================

litery = ["p", "q"]
n = 4

# 1. Wypisz wszystkie liczby od 1 do n włącznie.

for liczba in range(1, n + 1):
    print(liczba)

# 2. Wypisz wszystkie elementy listy litery.

for element in litery:
    print(element)

# 3. Połącz każdą literę z liczbą 1,
#    korzystając z konwersji str().
#
# Oczekiwany wynik:
# p1
# q1

for element in litery:
    print(element + str(1))

# 4. Wykonaj poprzednie polecenie za pomocą f-string.

for element in litery:
    print(f"{element}1")

# 5. Utwórz dwie zagnieżdżone pętle.
#
# Pętla zewnętrzna ma przechodzić po liczbach.
# Pętla wewnętrzna ma przechodzić po literach.
#
# Oczekiwany wynik:
# 1 p
# 1 q
# 2 p
# 2 q
# 3 p
# 3 q
# 4 p
# 4 q

for liczba in range(1, n + 1):
    for element in litery:
        print(element, liczba)

# 6. Połącz literę oraz liczbę w jeden napis.
#
# Oczekiwany wynik:
# p1
# q1
# p2
# q2
# p3
# q3
# p4
# q4

for liczba in range(1, n + 1):
    for element in litery:
        print(element + str(liczba))

# 7. Utwórz pustą listę wynik.

wynik = []

# 8. Dodaj wszystkie utworzone napisy do listy.
#    Wykorzystaj dwie zagnieżdżone pętle.

for liczba in range(1, n + 1):
    for element in litery:
        wynik.append(element + str(liczba))

# 9. Wypisz listę wynik.
#
# Oczekiwany wynik:
# ["p1", "q1", "p2", "q2", "p3", "q3", "p4", "q4"]

print(wynik)

# 10. ZADANIE Z KOLOKWIUM
#
# Napisz funkcję polacz(lista, n), która przyjmuje
# listę napisów oraz liczbę n i zwraca listę
# wszystkich kombinacji napisów z liczbami
# od 1 do n.
#
# Dla każdego numeru zachowaj kolejność napisów
# z przekazanej listy.

def polacz(lista, n):
    wynik = []
    for liczba in range(1, n + 1):
        for element in lista:
           wynik.append(element + str(liczba))
    return wynik

# 11. Przetestuj funkcję dla poniższych danych.
#
# ["p", "q"], 4
# Wynik: ["p1", "q1", "p2", "q2", "p3", "q3", "p4", "q4"]
#
# ["A", "B", "C"], 3
# Wynik: ["A1", "B1", "C1", "A2", "B2", "C2",
#         "A3", "B3", "C3"]
#
# ["TEST"], 5
# Wynik: ["TEST1", "TEST2", "TEST3", "TEST4", "TEST5"]
#
# [], 4
# Wynik: []

lista = input("Podaj tekst: ").split()
n = int(input("Podaj liczbe n: "))
wynik = polacz(lista, n)
print(f"Wynik: {wynik}")

# 12. Zamień kolejność wykonywania pętli.
#
# Oczekiwany wynik:
# ["p1", "p2", "p3", "p4", "q1", "q2", "q3", "q4"]

def polacz_druga_wersja(lista, n):
    wynik = []
    for element in lista:
        for liczba in range(1, n + 1):
           wynik.append(element + str(liczba))
    return wynik

lista = input("Podaj tekst: ").split()
n = int(input("Podaj liczbe n: "))
wynik = polacz_druga_wersja(lista, n)
print(wynik)

# 13. DODATKOWE
#
# Rozwiąż zadanie z kolokwium przy użyciu
# list comprehension.
#
# Oczekiwany wynik:
# ["p1", "q1", "p2", "q2", "p3", "q3", "p4", "q4"]

def polacz_trzecia_wersja(lista, n):
        wynik = [element + str(liczba) for liczba in range(1, n + 1) for element in lista]
        return wynik

lista = input("Podaj tekst: ").split()
n = int(input("Podaj liczbe n: "))
wynik = polacz_trzecia_wersja(lista, n)
print(wynik)

# =========================================================
# ZADANIE 6 - PRZENOSZENIE ZER NA KONIEC LISTY
# =========================================================

liczby = [7, 10, 0, 9, 11, 0, 17]

# 1. Wypisz wszystkie elementy listy za pomocą pętli.

for element in liczby:
    print(element)

# 2. Wypisz wyłącznie elementy różne od zera.

for element in liczby:
    if element != 0:
        print(element)

# 3. Policz liczbę zer za pomocą count().

print(liczby.count(0))

# 4. Policz liczbę zer bez używania count().
#    Wykorzystaj pętlę for oraz instrukcję if.
#
# Wynik zapisz w zmiennej liczba_zer.

liczba_zer = 0
for element in liczby:
    if element == 0:
        liczba_zer += 1
print(f"Liczba zer to: {liczba_zer}")

# 5. Utwórz dwie puste listy:
#    - niezerowe
#    - zera

niezerowe = []
zera = []

# 6. Za pomocą pętli for i instrukcji if/else
#    przyporządkuj elementy do odpowiednich list.

for element in liczby:
    if element == 0:
        zera.append(element)
    else:
        niezerowe.append(element)

# 7. Wypisz obie listy.
#
# Oczekiwany wynik:
# niezerowe = [7, 10, 9, 11, 17]
# zera = [0, 0]

print(f"Niezerowe = {niezerowe}")
print(f"Zera = {zera}")

# 8. Połącz obie listy tak, aby wszystkie zera
#    znajdowały się na końcu.
#
# Oczekiwany wynik:
# [7, 10, 9, 11, 17, 0, 0]

print(niezerowe + zera)

# 9. Utwórz listę składającą się z pięciu zer
#    za pomocą operatora mnożenia.
#
# Oczekiwany wynik:
# [0, 0, 0, 0, 0]

nowa_lista = [0] * 5 #Nie wiem czy to o cos takiego dokladnie chodzilo
print(f"Nowa lista to: {nowa_lista}")

# 10. Wykorzystaj zmienną liczba_zer do utworzenia
#     odpowiedniej liczby zer na końcu listy.
#
# Nie wykorzystuj wcześniej utworzonej listy zera.

nowa_lista = [0] * liczba_zer
print(f"Nowa lista to: {nowa_lista}")

# 11. ZADANIE Z KOLOKWIUM
#
# Napisz funkcję przenies_zera(lista),
# która przenosi wszystkie zera na koniec listy,
# zachowując kolejność pozostałych elementów.
#
# Funkcja powinna zwracać listę wynikową.
#
# Nie używaj sort() ani sorted().

def przenies_zera(lista):
    zero = []
    niezerowe = []
    for element in lista:
        if element == '0' or element == 0: #Nie udalo mi sie zamienic listy na ciag liczb calkowitych stad '0'
            zero.append(element)
        else:
            niezerowe.append(element)
    wynik = niezerowe + zero
    return wynik

# 12. Przetestuj funkcję dla poniższych danych.
#
# [7, 10, 0, 9, 11, 0, 17]
# Wynik: [7, 10, 9, 11, 17, 0, 0]
#
# [0, 0, 0]
# Wynik: [0, 0, 0]
#
# [1, 2, 3]
# Wynik: [1, 2, 3]
#
# [0, -2, 0, 5]
# Wynik: [-2, 5, 0, 0]
#
# []
# Wynik: []

lista = [int(x) for x in input("Podaj liste: ").split()]
wynik = przenies_zera(lista)
print(f"Wynik: {wynik}")

# 13. DODATKOWE
#
# Przenieś wszystkie liczby ujemne na koniec listy.
# Zachowaj kolejność elementów wewnątrz obu grup.

A = [3, -1, 5, -7, 2, 0, -4]

# Oczekiwany wynik:
# [3, 5, 2, 0, -1, -7, -4]

mniejsze_od_zera = []
reszta = []
for element in A:
    if element < 0:
        mniejsze_od_zera.append(element)
    else:
        reszta.append(element)
wynik = reszta + mniejsze_od_zera
print(wynik)

# 14. DODATKOWE - TRUDNIEJSZE
#
# Napisz funkcję przenies_zera_inplace(lista),
# która przeniesie wszystkie zera na koniec listy
# bez tworzenia dodatkowej listy wynikowej.
#
# Zmodyfikuj przekazaną listę bezpośrednio.
# Zachowaj kolejność elementów niezerowych.
#
# Nie używaj sort(), sorted() ani count().

A = [0, 5, 0, 3, 8, 0, 2, 0, 1]

# Oczekiwany wynik:
# [5, 3, 8, 2, 1, 0, 0, 0, 0]



A = [1,2,4,6,8,10]

# stwórz mi liste, która zawiera kwadraty kazdej liczby
# [warunek/ cos for x in A]
kwadraty = [ i ** 2 for i in A ]


B = [1,2,3,4,5,6,7,8,9,10]

parzyste = [i for i in B if i %2 == 0]
# samo if - za forem
# if z else -> przed forem 

liczby = [1, 2, 3, 4, 5, 6]

nieparzyste_kwadraty = [i ** 2 for i in A if i % 2 != 0]


wyniki = [10, 45, 50, 82, 30]

#lista status, która jezeli wynik >= 50 to dodaje "zdane" w p.p "poprawa"

status = ["zdane" if ocena >= 50 else "poprawa" for ocena in wyniki]

temperatury = [18, 25, 12, 30, 15, 22]

cieplo_czy_zimno = ["cieplo" if temperatura >= 20 else "zimno" for temperatura in temperatury]
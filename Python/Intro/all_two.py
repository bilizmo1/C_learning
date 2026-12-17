
# =========================================================
# ZADANIE 1 - OPERATORY LOGICZNE AND, OR, NOT
# =========================================================
# and - &&
# or - ||
# !
# priorytety -> (), not, and, or
print(True or False and False)
print((True or False) and False)


tekst = "Python jest ciekawy ale wymaga praktyki"

# 1. Sprawdź, czy w tekście występuje słowo "Python".

if "Python" in tekst:
    print("True")
else:
    print("False")

print("Python" in tekst)

# 2. Sprawdź, czy w tekście występuje słowo "Java".

print("Java" in tekst)

# 3. Sprawdź, czy w tekście występuje jednocześnie
#    słowo "Python" oraz słowo "praktyki".
#
# Wykorzystaj operator and.

print(("Python" and "praktyki") in tekst)
print("Python" in tekst and "praktyki" in tekst)


# 4. Sprawdź, czy w tekście występuje przynajmniej
#    jedno ze słów: "Python", "Java".
#
# Wykorzystaj operator or.

print("Python" in tekst or "Java" in tekst)

# 5. Sprawdź, czy w tekście nie występuje słowo "Java".
#
# Wykorzystaj operator not in.

print("Java" not in tekst)

# 6. Sprawdź, czy w tekście występuje słowo "Python"
#    lub "Java", a jednocześnie występuje "praktyki".
#
# Zastosuj odpowiednie nawiasy.

print(("Python" in tekst or "Java" in tekst) and "praktyki" in tekst)

# 7. Sprawdź wartość logiczną poniższych obiektów
#    za pomocą funkcji bool().

# ""
# "Python"
# 0
# 1
# -5
# []
# [0]
# {}
# {"a": 0}
# None

print(bool(""))
bool(0)

# 8. Przeanalizuj poniższy kod.

tekst = "Lubię matematykę"

if "Python" or "Java" in tekst: # if ("Python") or ("Java" in teskt)
    print("Znaleziono")
else:
    print("Nie znaleziono")

# Dlaczego program wypisuje "Znaleziono",
# mimo że żadne z tych słów nie występuje w tekście?


# 9. Popraw powyższy warunek.

if "Python" in tekst or "Java" in tekst:
    print("Znaleziono")
else:
    print("Nie znaleziono")

# 10. Przeanalizuj kolejny błędny warunek.

if ("Python" and "matematykę") in tekst:
    print("Znaleziono oba słowa")

# Czy program rzeczywiście sprawdza obecność obu słów?
# Popraw warunek.

if "Python" in tekst and "matematykę" in tekst:
    print("Znaleziono oba słowa")

# 11. Sprawdź wyniki poniższych wyrażeń.
#     Najpierw spróbuj przewidzieć wynik.

# True and False - 1 ^ 0 = 0
# True or False - 1 v 0 = 1
# False or False - 0 v 0 = 0
# not True - !1 = 0
# not False - !0 = 1
# True and True or False - 1 ^ 1 v 0 = 1 v 0 = 1
# True or False and False - 1 v 0 ^ 0 = 1 v 0 = 1
# (True or False) and False - (1 v 0) ^ 0 = 1 ^ 0 = 0


# 12. Sprawdź różnicę pomiędzy wyszukiwaniem
#     fragmentu napisu a wyszukiwaniem całego słowa.

tekst = "Programowanie jest interesujące"

# Czy "gram" in tekst zwróci True?
# Czy "gram" in tekst.split() zwróci True?
# Wyjaśnij różnicę.


# 13. ZADANIE Z KOLOKWIUM
#
# Napisz funkcję sprawdz_tekst(tekst), która zwraca True,
# jeżeli:
#
# - tekst zawiera słowo "python" lub "java",
# - tekst zawiera słowo "programowanie",
# - tekst nie zawiera słowa "nudne".
#
# Funkcja ma ignorować wielkość liter.
# Sprawdzaj całe słowa, a nie fragmenty napisów.
# Zakładamy brak interpunkcji.

def sprawdz_tekst(tekst):
    tekst = tekst.lower()
    if (("python" in tekst.split() or "java" in tekst.split()) and "programowanie" in tekst.split()) and "nudne" not in tekst.split():
        return True
    else:
        return False

# 14. Przetestuj funkcję.

# "Python programowanie"             -> True
# "Java programowanie"               -> True
# "PYTHON PROGRAMOWANIE"              -> True
# "Python jest nudne programowanie"  -> False
# "Python matematyka"                 -> False
# "JavaScript programowanie"         -> False
# ""                                 -> False

#tekst = input("Podaj tekst: ")
#wynik = sprawdz_tekst(tekst)
#print(wynik)

# 15. DODATKOWE
#
# Napisz funkcję sprawdz_haslo(haslo).
#
# Hasło jest poprawne, jeżeli:
# - ma minimum 8 znaków,
# - zawiera przynajmniej jedną cyfrę,
# - zawiera przynajmniej jedną wielką literę,
# - nie zawiera spacji.
#
# Wykorzystaj pętlę for oraz metody:
# isdigit(), isupper().
#
# Funkcja powinna zwracać True lub False.




# =========================================================
# ZADANIE 2 - SPLIT(), JOIN(), FIND(), INDEX() I SLICING
# =========================================================

zdanie = "Ala ma bardzo dużego czarnego kota"


# 1. Wypisz długość napisu.

print(len(zdanie))

# 2. Zamień napis na listę słów za pomocą split().

slowa = zdanie.split()

# 3. Wypisz długość otrzymanej listy.

print(len(zdanie))

# 4. Wyjaśnij różnicę między:
#
# len(zdanie)
# len(zdanie.split())


# 5. Znajdź indeks znaku, od którego rozpoczyna się
#    słowo "bardzo", za pomocą find().

print(zdanie.find("bardzo"))

# 6. Znajdź indeks słowa "bardzo" na liście słów.

print(slowa.index("bardzo"))

# 7. Porównaj wyniki podpunktów 5 i 6.
#    Dlaczego są różne?


# 8. Wypisz pierwsze trzy znaki napisu.

print(zdanie[:3])

# 9. Wypisz pierwsze trzy słowa zdania.

print(slowa[:3])

# 10. Wypisz wszystkie słowa przed słowem "bardzo".
#
# Oczekiwany wynik:
# ["Ala", "ma"]

print(slowa[:slowa.index("bardzo")])

# 11. Wypisz wszystkie słowa po słowie "czarnego".
#
# Oczekiwany wynik:
# ["kota"]

print(slowa[slowa.index("czarnego") + 1:])

# 12. Wypisz fragment listy od słowa "bardzo"
#     do słowa "czarnego" włącznie.
#
# Oczekiwany wynik:
# ["bardzo", "dużego", "czarnego"]

print(slowa[slowa.index("bardzo"):slowa.index("czarnego") + 1])

# 13. Utwórz nową listę, w której powyższy fragment
#     zostanie zastąpiony słowem "małego".
#
# Oczekiwany wynik:
# ["Ala", "ma", "małego", "kota"]


nowa_lista = slowa[:slowa.index("bardzo")] + ["małego"] + slowa[slowa.index("kota"):]
print(nowa_lista)

# 14. Połącz elementy listy za pomocą join().
#
# Oczekiwany wynik:
# "Ala ma małego kota"

print(" ".join(nowa_lista))

# 15. Połącz poniższe elementy na cztery sposoby.

A = ["Python", "Java", "C", "SQL"]

# Oczekiwane wyniki:
#
# Python Java C SQL
# Python, Java, C, SQL
# Python-Java-C-SQL
# PythonJavaCSQL

print(" ".join(A))
print(", ".join(A))
print("-".join(A))
print("".join(A))

# 16. Sprawdź, co się stanie po wykonaniu:

napis = "Python"

print(" ".join(napis))

# Wyjaśnij otrzymany wynik.


# 17. Sprawdź, co się stanie, jeżeli wyszukasz
#     nieistniejący element za pomocą:
#
# find()
# index()
#
# Która metoda zwraca -1?
# Która metoda zgłasza wyjątek ValueError?


# 18. ZADANIE Z KOLOKWIUM
#
# Napisz funkcję zamien_fragment(tekst, poczatek, koniec,
#                               zamiennik).
#
# Funkcja ma zastąpić wszystkie słowa od pierwszego
# wystąpienia słowa poczatek do pierwszego wystąpienia
# słowa koniec znajdującego się na jego pozycji lub później.
#
# Jeżeli nie można znaleźć odpowiedniego fragmentu,
# zwróć oryginalny tekst.
#
# Wykorzystaj:
# split(), index(), slicing, join(), in.
#
# Zakładamy pojedyncze spacje pomiędzy słowami
# oraz brak interpunkcji.

def zamien_fragment(tekst, poczatek, koniec, zamiennik):
    slowa = tekst.split()
    if poczatek in slowa and koniec in slowa:
        slowa[slowa.index(poczatek):slowa.index(koniec) + 1] = zamiennik.split()
        return " ".join(slowa)
    else:
        return slowa

# 19. Przetestuj funkcję.

#print(zamien_fragment(
#   "Ala ma bardzo dużego czarnego kota",
#   "bardzo", "czarnego", "małego"
#))


#Wynik: "Ala ma małego kota"


# zamien_fragment(
#     "film nie był taki słaby jak myślałem",
#     "nie", "słaby", "dobry"
# )
#
# Wynik: "film dobry jak myślałem"


# zamien_fragment(
#     "film był słaby",
#     "nie", "słaby", "dobry"
# )
#
# Wynik: "film był słaby"


# zamien_fragment(
#     "słaby film nie był ciekawy",
#     "nie", "słaby", "dobry"
# )
#
# Wynik: "słaby film nie był ciekawy"


# zamien_fragment(
#     "słaby film nie był słaby",
#     "nie", "słaby", "dobry"
# )
#
# Wynik: "słaby film dobry"


# 20. DODATKOWE
#
# Rozwiąż zadanie bez używania metody index().
# Wykorzystaj pętlę for i enumerate().




# =========================================================
# ZADANIE 3 - KONWERSJA TYPÓW I WCZYTYWANIE LIST
# =========================================================

dane = "10 20 30 0 -5 100"


# 1. Wypisz typ zmiennej dane.

print(type(dane))

# 2. Podziel napis na listę elementów za pomocą split().

lista_elemenetow = dane.split()
print(lista_elemenetow)

# 3. Wypisz typ otrzymanej listy.

print(type(lista_elemenetow))

# 4. Wypisz typ pierwszego elementu listy.

print(type(lista_elemenetow[0]))

# 5. Spróbuj dodać do siebie pierwsze dwa elementy.
#
# Jaki otrzymasz wynik?
# Dlaczego nie jest to liczba 30?

print(lista_elemenetow[0] + lista_elemenetow[1])

# 6. Zamień pierwszy element listy na liczbę całkowitą
#    za pomocą int().

print(int(lista_elemenetow[0]) + int(lista_elemenetow[1]))

# 7. Utwórz pustą listę liczby.

liczby = []

# 8. Za pomocą pętli for zamień wszystkie elementy
#    listy napisów na liczby całkowite.
#
# Dodaj je do listy liczby.
#
# Oczekiwany wynik:
# [10, 20, 30, 0, -5, 100]

for element in lista_elemenetow:
    liczby.append(int(element))
print(liczby)

# 9. Wykonaj poprzednie zadanie za pomocą
#    list comprehension.

drugie_liczby = [int(element) for element in lista_elemenetow]
print(drugie_liczby)

# 10. Wykonaj to samo zadanie za pomocą map() i list().

liczby_map = list(map(int, lista_elemenetow))

# 11. Oblicz sumę wszystkich liczb.

print(sum(liczby))

# 12. Oblicz średnią arytmetyczną.

srednia_arytmetyczna = sum(liczby) / len(liczby)
print(round(srednia_arytmetyczna, 2))

# 13. Znajdź największą i najmniejszą liczbę.

print(f"Najwieksza liczba: {max(liczby)}, najmniejsza liczba: {min(liczby)}")

# 14. Policz, ile elementów jest równych zero.

print(f"Liczba zer: {liczby.count(0)}")

# 15. Policz, ile elementów jest większych od zera.

x = sum(1 for element in liczby if element > 0)
print(x)

# 16. Policz, ile elementów jest mniejszych od zera.

y = sum(1 for element in liczby if element < 0)
print(y)

# 17. Wczytaj od użytkownika dowolną liczbę
#     liczb całkowitych oddzielonych spacjami.
#
# Przykładowe wejście:
# 10 20 -5 0 30
#
# Oczekiwany typ:
# list[int]

#lista = [ int(x) for x in (input("Podaj liczby: ").split())]
#print(lista)

# 18. ZADANIE Z KOLOKWIUM
#
# Napisz funkcję analizuj_liczby(tekst), która przyjmuje
# napis zawierający liczby całkowite oddzielone spacjami.
#
# Funkcja powinna zwrócić słownik zawierający:
#
# - liczbę wszystkich elementów,
# - sumę elementów,
# - średnią arytmetyczną,
# - liczbę elementów dodatnich,
# - liczbę elementów ujemnych,
# - liczbę zer.
#
# Dla pustego napisu przyjmij średnią równą None.

def analizuj_liczby(tekst):
    tekst1 = [int(x) for x in tekst.split()]
    suma_elementow = sum(tekst1)
    if tekst1 != "":
        srednia_arytmetycznaa = sum(tekst1) / len(tekst1)
    else:
        srednia_arytmetycznaa = None
    liczba_elementow_dodatnich = sum(1 for element in tekst1 if element > 0)
    liczba_elementow_ujemnych = sum(1 for element in tekst1 if element < 0)
    liczba_zer = tekst1.count(0)

    return {
        "suma_elementów" : suma_elementow,
        "srednia_arytmetyczna" : srednia_arytmetycznaa,
        "liczba_elementow_dodatnich" : liczba_elementow_dodatnich,
        "liczba_elementow_ujemnych" : liczba_elementow_ujemnych,
        "liczba_zer" : liczba_zer
    }

# 19. Przetestuj funkcję.

#print(analizuj_liczby("10 -5 0 20 -10"))
#
# Oczekiwany wynik:
#
# {
#     "liczba_elementow": 5,
#     "suma": 15,
#     "srednia": 3.0,
#     "dodatnie": 2,
#     "ujemne": 2,
#     "zera": 1
# }


# analizuj_liczby("0 0 0")
# analizuj_liczby("-1 -2 -3")
# analizuj_liczby("10")
# analizuj_liczby("")


# 20. DODATKOWE
#
# Napisz funkcję konwertuj(tekst), która zamienia
# poprawne liczby całkowite na int(), a pomija elementy,
# których nie można zamienić na liczby.
#
# Wykorzystaj try/except ValueError.
#
# Przykład:
# "10 kot -5 0 Python 20"
#
# Wynik:
# [10, -5, 0, 20]




# =========================================================
# ZADANIE 4 - SŁOWNIKI I CZĘSTOTLIWOŚĆ WYSTĘPOWANIA
# =========================================================

tekst = "ABRACADABRA"


# 1. Wypisz wszystkie litery napisu.

for litera in tekst:
    print(litera)

# 2. Utwórz zbiór unikatowych liter.

unikatowe_litery = set(tekst)
print(unikatowe_litery)

# 3. Policz liczbę unikatowych liter.

print(f"Liczba wystapien unikalnych liter: len(unikatowe_litery)")

# 4. Policz wystąpienia litery "A" za pomocą count().

print(f"Liczba wystapien litery 'A': {tekst.count("A")}")

# 5. Policz wystąpienia każdej litery,
#    wykorzystując zbiór i metodę count().

for element in unikatowe_litery:
    print(f"Liczba wystapien: {element} wynosi: {tekst.count(element)}")

# 6. Utwórz pusty słownik czestotliwosc.

czestotliwosc = {}

# 7. Za pomocą pętli for oraz instrukcji if/else
#    zapisz w słowniku liczbę wystąpień każdej litery.
#
# Nie używaj count().
#
# Oczekiwany wynik:
# {"A": 5, "B": 2, "R": 2, "C": 1, "D": 1}

for litera in tekst:
    if litera in czestotliwosc:
        czestotliwosc[litera] += 1
    else:
        czestotliwosc[litera] = 1
print(czestotliwosc)

# 8. Wypisz wszystkie klucze za pomocą keys().

print(czestotliwosc.keys())

# 9. Wypisz wszystkie wartości za pomocą values().

print(czestotliwosc.values())

# 10. Wypisz klucze i wartości za pomocą items().

print(czestotliwosc.items())

# 11. Sprawdź działanie metody get().
#
# Pobierz wartość dla klucza "A".
# Pobierz wartość dla klucza "Z".
# Pobierz wartość dla klucza "Z" z wartością domyślną 0.

print(f"Wartosc dla klucza 'A': {czestotliwosc.get("A")}")
print(f"Wartosc dla klucza 'Z': {czestotliwosc.get("Z")}")
print(f"Wartosc dla klucza 'Z': {czestotliwosc.get("Z", 0)}")

# 12. Utwórz ponownie słownik częstotliwości,
#     tym razem bez używania instrukcji if/else.
#
# Wykorzystaj metodę get().

czestotliwosc = {}
for litera in tekst:
    czestotliwosc[litera] = czestotliwosc.get(litera, 0) + 1
print(czestotliwosc)

# 13. Wypisz litery, które występują więcej niż jeden raz.
#
# Oczekiwany wynik:
# A, B, R

wiecej_niz_raz = [litera for litera, liczba in czestotliwosc.items() if liczba > 1]
print(", ".join(wiecej_niz_raz))


# 14. Wypisz litery, które występują dokładnie jeden raz.
#
# Oczekiwany wynik:
# C, D

dokladnie_raz = [litera for litera, liczba in czestotliwosc.items() if liczba == 1]
print(", ".join(dokladnie_raz))

# 15. Znajdź największą wartość w słowniku.

print(f"Najwieksza wartosc w slowniku to: {max(czestotliwosc.values())}")

# 16. Znajdź literę występującą najczęściej.
#
# Wykorzystaj pętlę for i instrukcję if.
#
# Oczekiwany wynik:
# A

max_liczba = 0
max_litera = ""
for litera, liczba in czestotliwosc.items():
    if liczba > max_liczba:
        max_liczba = liczba
        max_litera = litera
print(max_litera)

# 17. Napisz funkcję policz_litery(tekst),
#     która zwraca słownik częstotliwości liter.

tekst1 = "ABRACADABRA"

def policz_litery(tekst1):
    czestotliwosc1 = {}
    for litera1 in tekst1:
        if litera1 in czestotliwosc1:
            czestotliwosc1[litera1] += 1
        else:
            czestotliwosc1[litera1] = 1
    return czestotliwosc1

wynik = policz_litery(tekst1)
print(wynik)

# 18. ZADANIE Z KOLOKWIUM
#
# Napisz funkcję anagram_slownik(a, b), która sprawdza,
# czy dwa napisy są anagramami.
#
# Wykorzystaj funkcję policz_litery().
#
# Nie używaj:
# - sorted()
# - sort()
# - count()
#
# Ignoruj wielkość liter oraz spacje.
#
# Funkcja powinna zwracać True lub False.

def anagram_slownik(a, b):
    if policz_litery(a.lower().replace(" ", "")) == policz_litery(b.lower().replace(" ", "")):
        return True
    else:
        return False

# 19. Przetestuj funkcję.

# "kot", "tok"           -> True
# "czarny", "narcyz"     -> True
# "AAB", "ABB"           -> False
# "Roma", "A MOR"        -> True
# "Python", "Java"       -> False
# "", ""                 -> True
# "", "a"                -> False

#wynik = anagram_slownik("kot", "tok")
#wynik = anagram_slownik("czarny", "narcyz")
#wynik = anagram_slownik("AAB", "ABB")
#wynik = anagram_slownik("Roma", "A MOR")
#wynik = anagram_slownik("Python", "Java")
#wynik = anagram_slownik("", "")
wynik = anagram_slownik("", "a")
print(wynik)

# 20. DODATKOWE
#
# Napisz funkcję pierwsza_unikatowa(tekst),
# która zwraca pierwszą literę występującą
# w napisie dokładnie jeden raz.
#
# Jeżeli takiej litery nie ma, zwróć None.
#
# Zachowaj kolejność występowania liter.
#
# Przykłady:
# "ABACBD"    -> "C"
# "AABBCC"    -> None
# "PYTHON"    -> "P"
# ""          -> None




# =========================================================
# ZADANIE 5 - USUWANIE DUPLIKATÓW Z LISTY
# =========================================================

liczby = [4, 2, 4, 7, 2, 9, 7, 1, 4]


# 1. Wypisz wszystkie elementy listy.

for element in liczby:
    print(element)

# 2. Zamień listę na zbiór.

zbior = set(liczby)
print(type(zbior))

# 3. Zamień otrzymany zbiór ponownie na listę.

lista = list(zbior)
print(type(lista))

# 4. Porównaj kolejność elementów z pierwotną listą.
#
# Czy set() gwarantuje zachowanie kolejności?

print(liczby)
print(lista) #--> NIE

# 5. Utwórz pustą listę wynik.

wynik = []

# 6. Za pomocą pętli for dodawaj do listy wynik
#    wyłącznie elementy, których jeszcze w niej nie ma.
#
# Wykorzystaj operator not in.
#
# Oczekiwany wynik:
# [4, 2, 7, 9, 1]

for element in liczby:
    if element not in wynik:
        wynik.append(element)

print(wynik)

# 7. Utwórz pusty zbiór widziane.

widziane = []
widziane = set(widziane)
print(type(widziane))

# 8. Dodaj do zbioru wszystkie elementy pierwotnej listy
#    za pomocą pętli for i metody add().

for element in liczby:
    widziane.add(element)
print(widziane)

# 9. Rozwiąż zadanie usuwania duplikatów,
#    wykorzystując jednocześnie listę wynik
#    oraz zbiór widziane.
#
# Jeżeli element nie znajduje się w zbiorze:
# - dodaj go do listy wynik,
# - dodaj go do zbioru widziane.

for element in liczby:
    if element not in zbior:
        wynik.append(element)
        widziane.add(element)

print(f"Wynik: {wynik}")
print(f"Widziane: {widziane}")

# 10. Zastanów się, dlaczego wyszukiwanie elementu
#     w zbiorze jest zazwyczaj szybsze niż w liście.

#Poniewaz zbior sam w sobie nie zawiera duplikatow?

# 11. ZADANIE Z KOLOKWIUM
#
# Napisz funkcję usun_duplikaty(lista), która usuwa
# powtarzające się elementy, zachowując kolejność
# ich pierwszego wystąpienia.
#
# Zakładamy, że elementami są liczby lub napisy.
#
# Funkcja ma zwracać nową listę.
# Nie modyfikuj listy wejściowej.

def usun_duplikaty(lista):
    unikalne = []
    for element in lista:
        if element not in unikalne:
            unikalne.append(element)
    return unikalne

# 12. Przetestuj funkcję.

# [4, 2, 4, 7, 2, 9]       -> [4, 2, 7, 9]
# [1, 1, 1, 1]             -> [1]
# [1, 2, 3]                -> [1, 2, 3]
# ["A", "B", "A", "C"]     -> ["A", "B", "C"]
# []                       -> []

#lista = input("Podaj liste: ").split()
#wynik = usun_duplikaty(lista)
#print(wynik)

# 13. Utwórz słownik przechowujący liczbę wystąpień
#     każdego elementu pierwotnej listy.

liczba_wystapien = {}
for cyfra in liczby:
    if cyfra in liczba_wystapien:
        liczba_wystapien[cyfra] += 1
    else:
        liczba_wystapien[cyfra] = 1
print(liczba_wystapien)

# 14. Napisz funkcję tylko_unikatowe(lista), która zwraca
#     elementy występujące dokładnie jeden raz.
#
# Przykład:
# [4, 2, 4, 7, 2, 9]
#
# Wynik:
# [7, 9]

def tylko_unikatowe(lista):
    unikatowe = [liczba for liczba in lista if lista.count(liczba) == 1]
    return unikatowe
print(tylko_unikatowe([4, 2, 4, 7, 2, 9]))

# 15. Napisz funkcję tylko_duplikaty(lista), która zwraca
#     elementy występujące więcej niż jeden raz.
#
# Każdy element ma znaleźć się w wyniku tylko raz.
# Zachowaj kolejność pierwszego wystąpienia.
#
# Przykład:
# [4, 2, 4, 7, 2, 9, 4]
#
# Wynik:
# [4, 2]

def tylko_duplikaty(lista):
    duplikaty = [liczba for liczba in lista if lista.count(liczba) > 1]
    return usun_duplikaty(duplikaty)
print(tylko_duplikaty([4, 2, 4, 7, 2, 9]))

# 16. DODATKOWE
#
# Napisz funkcję wspolne_elementy(a, b), która zwraca
# elementy występujące w obu listach.
#
# Nie powielaj elementów.
# Zachowaj kolejność pierwszego wystąpienia z listy a.
#
# Przykład:
#
# a = [5, 2, 3, 5, 8, 1]
# b = [8, 5, 2, 9]
#
# Wynik:
# [5, 2, 8]




# =========================================================
# ZADANIE 6 - PĘTLE ZAGNIEŻDŻONE I LISTY DWUWYMIAROWE
# =========================================================

macierz = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]


# 1. Wypisz pierwszy wiersz macierzy.

print(macierz[1])

# 2. Wypisz ostatni wiersz macierzy.

print(macierz[len(macierz) - 1])

# 3. Wypisz element 50 za pomocą dwóch indeksów.

print(macierz[1][1])

# 4. Wypisz element 90 na dwa sposoby,
#    wykorzystując indeksy dodatnie i ujemne.

print(macierz[2][2])
print(macierz[-1][-1])

# 5. Policz liczbę wierszy macierzy.

print(len(macierz))

# 6. Policz liczbę kolumn macierzy.

print(len(macierz[0]))

# 7. Wypisz każdy wiersz za pomocą pętli for.

for wiersz in macierz:
    print(wiersz)

# 8. Wypisz wszystkie pojedyncze elementy macierzy
#    za pomocą dwóch zagnieżdżonych pętli.

for wiersz in macierz:
    for element in wiersz:
        print(element)

# 9. Wypisz indeks wiersza, indeks kolumny oraz wartość.
#
# Oczekiwany format:
#
# [0][0] = 10
# [0][1] = 20
# [0][2] = 30
# [1][0] = 40
# ...


# 10. Oblicz sumę wszystkich elementów macierzy.


# 11. Oblicz sumę każdego wiersza.
#
# Oczekiwany wynik:
# [60, 150, 240]


# 12. Oblicz sumę każdej kolumny.
#
# Oczekiwany wynik:
# [120, 150, 180]


# 13. Utwórz pustą listę wynik.


# 14. Dodaj wszystkie pojedyncze elementy macierzy
#     do listy wynik.
#
# Oczekiwany wynik:
# [10, 20, 30, 40, 50, 60, 70, 80, 90]


# 15. Wykonaj poprzednie zadanie za pomocą
#     list comprehension.


# 16. ZADANIE Z KOLOKWIUM
#
# Napisz funkcję splaszcz(macierz), która zamienia
# listę dwuwymiarową na listę jednowymiarową.
#
# Zachowaj kolejność elementów.
#
# Uwzględnij możliwość otrzymania wierszy
# o różnych długościach.


# 17. Przetestuj funkcję.

# [[1, 2], [3, 4]]        -> [1, 2, 3, 4]
# [[1], [2, 3], [4, 5]]   -> [1, 2, 3, 4, 5]
# [[], [1, 2], []]        -> [1, 2]
# [[]]                    -> []
# []                      -> []


# 18. DODATKOWE
#
# Napisz funkcję znajdz_element(macierz, szukany),
# która zwraca indeks wiersza i kolumny pierwszego
# wystąpienia szukanego elementu jako krotkę.
#
# Jeżeli element nie występuje, zwróć None.
#
# Przykłady:
#
# znajdz_element(macierz, 50) -> (1, 1)
# znajdz_element(macierz, 90) -> (2, 2)
# znajdz_element(macierz, 15) -> None


# 19. DODATKOWE - TRUDNIEJSZE
#
# Napisz funkcję transponuj(macierz), która zamienia
# wiersze macierzy na kolumny.
#
# Zakładamy macierz prostokątną.
#
# Wejście:
# [
#     [1, 2, 3],
#     [4, 5, 6]
# ]
#
# Wynik:
# [
#     [1, 4],
#     [2, 5],
#     [3, 6]
# ]




# =========================================================
# ZADANIE 7 - MODYFIKACJA LISTY IN-PLACE
# =========================================================

A = [10, 20, 30]
B = A


# 1. Dodaj liczbę 40 do listy B.


# 2. Wypisz listę A oraz listę B.
#
# Wyjaśnij, dlaczego zmieniły się obie listy.


# 3. Sprawdź poniższe wyrażenia:
#
# A == B
# A is B
# id(A)
# id(B)


# 4. Utwórz kopię listy A za pomocą copy().
#    Nazwij ją C.


# 5. Dodaj liczbę 50 do listy C.


# 6. Wypisz listy A, B oraz C.
#
# Czy modyfikacja C wpływa na A?


# 7. Sprawdź różnicę pomiędzy == oraz is.


# 8. Utwórz poniższą listę.

liczby = [0, 5, 0, 3, 8, 0, 2, 0, 1]


# 9. Wypisz indeksy wszystkich elementów niezerowych.


# 10. Utwórz zmienną pozycja = 0.
#
# Za pomocą pętli przechodź po elementach listy.
#
# Za każdym razem, gdy znajdziesz element niezerowy:
# - wypisz jego wartość,
# - wypisz aktualną wartość zmiennej pozycja,
# - zwiększ pozycja o 1.


# 11. Zmodyfikuj poprzednie rozwiązanie.
#
# Zamiast wypisywać element niezerowy, zapisz go
# w liście pod indeksem pozycja.
#
# Następnie zwiększ pozycja o 1.


# 12. Po zakończeniu pętli uzupełnij wszystkie
#     pozostałe pozycje listy zerami.
#
# Wykorzystaj drugą pętlę for.
#
# Oczekiwany wynik:
# [5, 3, 8, 2, 1, 0, 0, 0, 0]


# 13. ZADANIE Z KOLOKWIUM
#
# Napisz funkcję przenies_zera_inplace(lista),
# która przenosi wszystkie zera na koniec listy.
#
# Wymagania:
# - zmodyfikuj oryginalną listę,
# - zachowaj kolejność elementów niezerowych,
# - nie twórz dodatkowej listy,
# - nie używaj sort(), sorted() ani count(),
# - funkcja powinna zwracać None.


# 14. Przetestuj funkcję.

# A = [0, 5, 0, 3, 8, 0, 2, 0, 1]
# przenies_zera_inplace(A)
# print(A)
#
# Wynik:
# [5, 3, 8, 2, 1, 0, 0, 0, 0]


# [0, 0, 0]        -> [0, 0, 0]
# [1, 2, 3]        -> [1, 2, 3]
# [0, -5, 0, 10]  -> [-5, 10, 0, 0]
# [0]              -> [0]
# []               -> []


# 15. Sprawdź za pomocą id(), czy funkcja rzeczywiście
#     modyfikuje ten sam obiekt.


# 16. DODATKOWE - TRUDNIEJSZE
#
# Napisz funkcję usun_zera_inplace(lista),
# która usuwa wszystkie zera z oryginalnej listy.
#
# Nie twórz dodatkowej listy.
# Nie używaj remove() ani pop().
#
# Możesz wykorzystać przypisywanie elementów
# oraz usunięcie końcowego fragmentu przez del.
#
# Przykład:
# [0, 5, 0, 3, 0, 2]
#
# Wynik:
# [5, 3, 2]




# =========================================================
# ZADANIE 8 - GRUPOWANIE DANYCH W SŁOWNIKACH
# =========================================================

studenci = [
    {"imie": "Anna", "ocena": 5},
    {"imie": "Jan", "ocena": 3},
    {"imie": "Maria", "ocena": 5},
    {"imie": "Adam", "ocena": 2},
    {"imie": "Kasia", "ocena": 4},
    {"imie": "Piotr", "ocena": 3},
    {"imie": "Ola", "ocena": 5},
    {"imie": "Marek", "ocena": 2}
]


# 1. Wypisz pierwszy słownik z listy.


# 2. Wypisz imię pierwszego studenta.


# 3. Wypisz ocenę ostatniego studenta.


# 4. Wypisz imiona wszystkich studentów.


# 5. Wypisz wszystkie oceny.


# 6. Oblicz średnią ocen.


# 7. Znajdź najwyższą ocenę.


# 8. Wypisz imiona wszystkich studentów,
#    którzy otrzymali najwyższą ocenę.


# 9. Utwórz listę studentów, którzy zaliczyli kolokwium.
#
# Warunek zaliczenia: ocena >= 3.


# 10. Utwórz listę studentów, którzy nie zaliczyli.


# 11. Oblicz procent studentów, którzy zaliczyli.


# 12. Utwórz słownik przechowujący liczbę wystąpień
#     każdej oceny.
#
# Oczekiwany wynik:
# {5: 3, 3: 2, 2: 2, 4: 1}


# 13. Utwórz pusty słownik grupy.


# 14. Przechodząc po liście studentów, grupuj ich
#     według otrzymanej oceny.
#
# Jeżeli ocena nie znajduje się w słowniku,
# utwórz dla niej pustą listę.
#
# Następnie dodaj imię studenta do odpowiedniej listy.
#
# Oczekiwany wynik:
#
# {
#     5: ["Anna", "Maria", "Ola"],
#     3: ["Jan", "Piotr"],
#     2: ["Adam", "Marek"],
#     4: ["Kasia"]
# }


# 15. Wypisz każdą ocenę oraz przypisanych studentów
#     za pomocą items() i join().
#
# Oczekiwany format:
#
# Ocena 5: Anna, Maria, Ola
# Ocena 3: Jan, Piotr
# Ocena 2: Adam, Marek
# Ocena 4: Kasia


# 16. ZADANIE Z KOLOKWIUM
#
# Napisz funkcję grupuj_studentow(studenci),
# która przyjmuje listę słowników i zwraca słownik
# grupujący imiona studentów według ocen.
#
# Zachowaj kolejność studentów wewnątrz grup.


# 17. Przetestuj funkcję dla:
#
# - pierwotnej listy studentów,
# - pustej listy,
# - jednego studenta,
# - studentów mających identyczne oceny.


# 18. DODATKOWE
#
# Napisz funkcję raport(studenci), która zwraca słownik:
#
# {
#     "liczba_studentow": ...,
#     "srednia": ...,
#     "najwyzsza_ocena": ...,
#     "najlepsi_studenci": [...],
#     "liczba_zaliczonych": ...,
#     "liczba_niezaliczonych": ...,
#     "procent_zaliczonych": ...,
#     "rozklad_ocen": {...}
# }
#
# Dla pustej listy przyjmij:
# - średnia: None,
# - najwyższa ocena: None,
# - procent zaliczonych: 0.0.




# =========================================================
# ZADANIE 9 - ZADANIE PRZEKROJOWE
# SYMULACJA KOLOKWIUM
# =========================================================

# Napisz funkcję analizuj_tekst(tekst), która:
#
# 1. Zamienia wszystkie litery na małe.
# 2. Usuwa znaki interpunkcyjne: . , ! ?
# 3. Dzieli tekst na listę słów.
# 4. Oblicza liczbę wszystkich słów.
# 5. Oblicza liczbę unikatowych słów.
# 6. Tworzy słownik częstotliwości słów.
# 7. Znajduje najczęściej występujące słowo.
# 8. Znajduje najdłuższe słowo.
# 9. Tworzy listę słów bez duplikatów,
#    zachowując kolejność pierwszego wystąpienia.
# 10. Tworzy listę słów występujących dokładnie raz.
#
# W przypadku remisu wybierz słowo,
# które wystąpiło jako pierwsze.
#
# Funkcja ma zwracać słownik.


tekst = "Python jest fajny. Python jest prosty!"


# Oczekiwany wynik:
#
# {
#     "liczba_slow": 6,
#     "liczba_unikatowych": 4,
#     "czestotliwosc": {
#         "python": 2,
#         "jest": 2,
#         "fajny": 1,
#         "prosty": 1
#     },
#     "najczestsze_slowo": "python",
#     "najdluzsze_slowo": "python",
#     "bez_duplikatow": ["python", "jest", "fajny", "prosty"],
#     "pojedyncze_slowa": ["fajny", "prosty"]
# }


# PRZYPADKI TESTOWE:
#
# "Python jest fajny. Python jest prosty!"
# "Ala ma kota, a kot ma Alę."
# "test test test"
# "Python"
# ""
# "   "
# "!!!"
#
# Jeżeli tekst nie zawiera żadnych słów:
# - liczba słów: 0,
# - liczba unikatowych: 0,
# - najczęstsze słowo: None,
# - najdłuższe słowo: None,
# - pozostałe kolekcje: puste.




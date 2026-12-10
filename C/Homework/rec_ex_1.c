#include <stdio.h>

/*
1. Kazde zadanie rozwiaz na dwa sposoby:
   - iteracyjnie,
   - rekurencyjnie.

2. W rozwiazaniu iteracyjnym:
   - korzystaj z petli for lub while,

3. W rozwiazaniu rekurencyjnym:
   - okresl warunek bazowy,
   - okresl krok rekurencyjny,
   - nie korzystaj z petli for ani while.

4. Porownaj wyniki obu implementacji.
   Obie funkcje powinny zwracac identyczne wyniki.

WARUNKI:
- Argumenty funkcji sa nieujemne.
- Wyniki mieszcza sie w zakresie typu int.

*/


/*
=========================================================
ZADANIE 1 - SUMA LICZB PARZYSTYCH
=========================================================

Napisz dwie funkcje, ktore obliczaja sume wszystkich
liczb parzystych od 1 do n.

Przyklad 1:
n = 8
2 + 4 + 6 + 8 = 20

Przyklad 2:
n = 7
2 + 4 + 6 = 12

Przyklad 3:
n = 1
Wynik: 0

Przyklad 4:
n = 0
Wynik: 0

Podpowiedz:
Wykorzystaj operator modulo, aby sprawdzic,
czy aktualna liczba jest parzysta.
*/

// ROZWIAZANIE ITERACYJNE

int suma_parzystych_iterative(int n){

    int suma = 0;

    for (int i = 1 ; i <= n ; i++) {
        if (i % 2 == 0) {
            suma = suma + i;
        }
    }

    return suma;
}


// ROZWIAZANIE REKURENCYJNE

int suma_parzystych_recursive(int n){

    // Warunek bazowy

    if (n < 1) {
        return 0;
    }

    // Krok rekurencyjny

    if (n % 2 == 0) {
        return n + suma_parzystych_recursive(n - 1);
    }
    return suma_parzystych_recursive(n - 1);
}


/*
=========================================================
ZADANIE 2 - SUMA KWADRATOW
=========================================================

Napisz dwie funkcje, ktore obliczaja sume kwadratow
wszystkich liczb od 1 do n.

Przyklad 1:
n = 4

1^2 + 2^2 + 3^2 + 4^2
1 + 4 + 9 + 16 = 30

Przyklad 2:
n = 3
Wynik: 14

Przyklad 3:
n = 0
Wynik: 0
*/

// ROZWIAZANIE ITERACYJNE

int suma_kwadratow_iterative(int n){

    int suma = 0;

    for(int i = 1 ; i <= n ; i++) {
            suma = suma + i * i;
    }

    return suma;
}


// ROZWIAZANIE REKURENCYJNE

int suma_kwadratow_recursive(int n){

    // Warunek bazowy

    if (n < 1) {
        return 0;
    }

    // Krok rekurencyjny

    return n * n + suma_kwadratow_recursive(n - 1);
}


/*
=========================================================
ZADANIE 3 - POTEGOWANIE
=========================================================

Napisz dwie funkcje, ktore obliczaja a do potegi n.

Nie korzystaj z funkcji pow().

Przyklad 1:
a = 2
n = 5

2 * 2 * 2 * 2 * 2 = 32

Przyklad 2:
a = 3
n = 3
Wynik: 27

Przyklad 3:
a = 5
n = 0
Wynik: 1

Podpowiedz:
a^n = a * a^(n-1)

Dla potrzeb zadania przyjmujemy, ze a^0 = 1,
rowniez dla a = 0.
*/

// ROZWIAZANIE ITERACYJNE

int potega_iterative(int a, int n){

    if (n == 0) {
        return 1;
    }

    int wynik = 1;
    for (int i = 1 ; i <= n ; i++) {
        wynik = wynik * a;
    }

    return wynik;
}


// ROZWIAZANIE REKURENCYJNE

int potega_recursive(int a, int n){

    // Warunek bazowy

    if (n == 0) {
        return 1;
    }

    // Krok rekurencyjny

    return a * potega_recursive(a, n - 1);
}


/*
=========================================================
ZADANIE 4 - MNOZENIE PRZEZ DODAWANIE
=========================================================

Napisz dwie funkcje, ktore obliczaja iloczyn
dwoch liczb calkowitych a oraz b.

Nie korzystaj z operatora mnozenia (*).

Wykorzystaj wielokrotne dodawanie.

Przyklad 1:
a = 5
b = 3

5 + 5 + 5 = 15

Przyklad 2:
a = 4
b = 6
Wynik: 24

Przyklad 3:
a = 7
b = 0
Wynik: 0
*/

// ROZWIAZANIE ITERACYJNE

int mnozenie_iterative(int a, int b){

    int wynik = 0;

    for (int i = 1 ; i <= b ; i++) {
        wynik = wynik + a;
    }

    return wynik;
}


// ROZWIAZANIE REKURENCYJNE

int mnozenie_recursive(int a, int b){

    // Warunek bazowy

    if (b < 1) {
        return 0;
    }

    // Krok rekurencyjny

    return a + mnozenie_recursive(a, b - 1);
}


/*
=========================================================
ZADANIE 5 - WYPISYWANIE LICZB MALEJACO
=========================================================

Napisz dwie funkcje, ktore wypisuja wszystkie
liczby od n do 1.

Funkcje nie zwracaja zadnej wartosci (void).

Przyklad 1:
n = 5

Wynik:
5 4 3 2 1

Przyklad 2:
n = 3

Wynik:
3 2 1

Dla n = 0 funkcje nie powinny nic wypisywac.
*/

// ROZWIAZANIE ITERACYJNE

void wypisz_malejaco_iterative(int n){

    for (int i = n ; i > 0 ; i--) {
        printf("%d ", i);
    }

}


// ROZWIAZANIE REKURENCYJNE

void wypisz_malejaco_recursive(int n){

    // Warunek bazowy

    if (n < 1) {
        return;
    }

    // Wypisanie aktualnej liczby

    printf("%d ", n);

    // Krok rekurencyjny

    wypisz_malejaco_recursive(n - 1);
}


/*
=========================================================
ZADANIE 6 - WYPISYWANIE LICZB ROSNACO
=========================================================

Napisz dwie funkcje, ktore wypisuja wszystkie
liczby od 1 do n.

Funkcje nie zwracaja zadnej wartosci (void).

Przyklad 1:
n = 5

Wynik:
1 2 3 4 5

Przyklad 2:
n = 3

Wynik:
1 2 3

Dla n = 0 funkcje nie powinny nic wypisywac.

Podpowiedz:
W rozwiazaniu rekurencyjnym zastanow sie,
czy printf() powinien znajdowac sie przed
wywolaniem rekurencyjnym, czy po nim.
*/

// ROZWIAZANIE ITERACYJNE

void wypisz_rosnaco_iterative(int n){

    for (int i = 1 ; i <= n ; i++) {
        printf("%d ", i);
    }

}


// ROZWIAZANIE REKURENCYJNE

void wypisz_rosnaco_recursive(int n){

    // Warunek bazowy

    if (n < 1) {
        return;
    }

    // Krok rekurencyjny

     wypisz_rosnaco_recursive(n - 1);

    // Wypisanie aktualnej liczby

    printf("%d ", n);

}


/*
=========================================================
ZADANIE 7 - ILOCZYN CYFR LICZBY
=========================================================

Napisz dwie funkcje, ktore obliczaja iloczyn
wszystkich cyfr podanej liczby.

Przyklad 1:
n = 234

2 * 3 * 4 = 24

Przyklad 2:
n = 1234

1 * 2 * 3 * 4 = 24

Przyklad 3:
n = 205

2 * 0 * 5 = 0

Przyklad 4:
n = 7
Wynik: 7

Przyklad 5:
n = 0
Wynik: 0

Podpowiedz:
n % 10 - ostatnia cyfra liczby
n / 10 - liczba bez ostatniej cyfry
*/

// ROZWIAZANIE ITERACYJNE

int iloczyn_cyfr_iterative(int n){

    int iloczyn = 1;

    do {
        int ostatnia_cyfra = n % 10;
        iloczyn = iloczyn * ostatnia_cyfra;
        n = n / 10;
    }
    while (n > 0);

    return iloczyn;
}


// ROZWIAZANIE REKURENCYJNE

int iloczyn_cyfr_recursive(int n){

    // Warunek bazowy

    if (n < 1) {
        return 1;
    }

    // Krok rekurencyjny

    return n % 10 * iloczyn_cyfr_recursive(n / 10);
}


/*
=========================================================
ZADANIE 8 - LICZBA CYFR PARZYSTYCH
=========================================================

Napisz dwie funkcje, ktore obliczaja,
ile cyfr parzystych znajduje sie w podanej liczbie.

Przyklad 1:
n = 123456

Cyfry parzyste: 2, 4, 6
Wynik: 3

Przyklad 2:
n = 13579
Wynik: 0

Przyklad 3:
n = 2048
Wynik: 4

Przyklad 4:
n = 0
Wynik: 1

Pamietaj, ze 0 jest cyfra parzysta.
*/

// ROZWIAZANIE ITERACYJNE

int liczba_cyfr_parzystych_iterative(int n){

    int licznik = 0;

    do {
        int ostatnia_cyfra = n % 10;
        if (ostatnia_cyfra % 2 == 0) {
            licznik++;
        }
        n = n / 10;
    }
    while (n > 0);

    return licznik;
}


// ROZWIAZANIE REKURENCYJNE

int liczba_cyfr_parzystych_recursive(int n){

    // Warunek bazowy

    if (n < 10) {
        return (n % 2 == 0) ? 1 : 0;
    }

    // Pobranie ostatniej cyfry

    int ostatnia_cyfra = n % 10;

    // Sprawdzenie parzystosci

    if (ostatnia_cyfra % 2 == 0) {
        return 1 + liczba_cyfr_parzystych_recursive(n / 10);
    }

    // Krok rekurencyjny

    return liczba_cyfr_parzystych_recursive(n / 10);
}


/*
=========================================================
ZADANIE 9 - ZLICZANIE WYSTAPIEN CYFRY
=========================================================

Napisz dwie funkcje, ktore obliczaja,
ile razy podana cyfra c wystepuje w liczbie n.

Zakladamy, ze c nalezy do przedzialu od 0 do 9.

Przyklad 1:
n = 122342
c = 2
Wynik: 3

Przyklad 2:
n = 55555
c = 5
Wynik: 5

Przyklad 3:
n = 1234
c = 9
Wynik: 0

Przyklad 4:
n = 10020
c = 0
Wynik: 3

Przyklad 5:
n = 0
c = 0
Wynik: 1
*/

// ROZWIAZANIE ITERACYJNE

int liczba_wystapien_iterative(int n, int c){

    int licznik = 0;

    do {
        int ostatnia_cyfra = n % 10;
        if (ostatnia_cyfra == c) {
            licznik++;
        }
        n = n / 10;
    }
    while (n > 0);

    return licznik;
}


// ROZWIAZANIE REKURENCYJNE

int liczba_wystapien_recursive(int n, int c) {
    // Warunek bazowy

    if (n < 10) {
        if(n == c){
            return 1;
        }
        return 0;

        //return (n == c) ? 1 : 0;
    }

    // Pobranie ostatniej cyfry

    int ostatnia_cyfra = n % 10;

    // Porownanie ostatniej cyfry z c

    if (ostatnia_cyfra == c) {
        return 1 + liczba_wystapien_recursive(n / 10, c);
    }

    // Krok rekurencyjny

    return liczba_wystapien_recursive(n / 10, c);
}


/*
=========================================================
ZADANIE 10 - NAJWIEKSZA CYFRA LICZBY
=========================================================

Napisz dwie funkcje, ktore znajduja
najwieksza cyfre podanej liczby.

Przyklad 1:
n = 5832
Wynik: 8

Przyklad 2:
n = 123456
Wynik: 6

Przyklad 3:
n = 999
Wynik: 9

Przyklad 4:
n = 4
Wynik: 4

Przyklad 5:
n = 0
Wynik: 0

Podpowiedz do rozwiazania rekurencyjnego:

1. Pobierz ostatnia cyfre liczby.
2. Rekurencyjnie znajdz najwieksza cyfre
   w pozostalej czesci liczby.
3. Porownaj obie wartosci.
4. Zwroc wieksza z nich.
*/

// ROZWIAZANIE ITERACYJNE

int najwieksza_cyfra_iterative(int n){

    int najwieksza_cyfra = n % 10;

    do {
        int ostatnia_cyfra = n % 10;
        if (ostatnia_cyfra > najwieksza_cyfra) {
            najwieksza_cyfra = ostatnia_cyfra;
        }
        n = n / 10;
    }
    while (n > 0);

    return najwieksza_cyfra;
}


// ROZWIAZANIE REKURENCYJNE

int najwieksza_cyfra_recursive(int n){

    // Warunek bazowy

    
    // Pobranie ostatniej cyfry


    // Krok rekurencyjny


    // Porownanie wynikow


    return 0;
}



int main(void){

    /*
    =====================================================
    ZADANIE 1 - SUMA LICZB PARZYSTYCH
    =====================================================
    */

    // printf("Iteracyjnie: %d\n", suma_parzystych_iterative(8));
    // printf("Rekurencyjnie: %d\n", suma_parzystych_recursive(8));
    // Oczekiwany wynik: 20

    // printf("Iteracyjnie: %d\n", suma_parzystych_iterative(7));
    // printf("Rekurencyjnie: %d\n", suma_parzystych_recursive(7));
    // Oczekiwany wynik: 12

    // printf("Iteracyjnie: %d\n", suma_parzystych_iterative(1));
    // printf("Rekurencyjnie: %d\n", suma_parzystych_recursive(1));
    // Oczekiwany wynik: 0


    /*
    =====================================================
    ZADANIE 2 - SUMA KWADRATOW
    =====================================================
    */

    // printf("Iteracyjnie: %d\n", suma_kwadratow_iterative(4));
    // printf("Rekurencyjnie: %d\n", suma_kwadratow_recursive(4));
    // Oczekiwany wynik: 30

    // printf("Iteracyjnie: %d\n", suma_kwadratow_iterative(3));
    // printf("Rekurencyjnie: %d\n", suma_kwadratow_recursive(3));
    // Oczekiwany wynik: 14

    // printf("Iteracyjnie: %d\n", suma_kwadratow_iterative(0));
    // printf("Rekurencyjnie: %d\n", suma_kwadratow_recursive(0));
    // Oczekiwany wynik: 0


    /*
    =====================================================
    ZADANIE 3 - POTEGOWANIE
    =====================================================
    */

    // printf("Iteracyjnie: %d\n", potega_iterative(2, 5));
    // printf("Rekurencyjnie: %d\n", potega_recursive(2, 5));
    // Oczekiwany wynik: 32

    // printf("Iteracyjnie: %d\n", potega_iterative(3, 3));
    // printf("Rekurencyjnie: %d\n", potega_recursive(3, 3));
    // Oczekiwany wynik: 27

    // printf("Iteracyjnie: %d\n", potega_iterative(5, 0));
    // printf("Rekurencyjnie: %d\n", potega_recursive(5, 0));
    // Oczekiwany wynik: 1


    /*
    =====================================================
    ZADANIE 4 - MNOZENIE PRZEZ DODAWANIE
    =====================================================
    */

    // printf("Iteracyjnie: %d\n", mnozenie_iterative(5, 3));
    // printf("Rekurencyjnie: %d\n", mnozenie_recursive(5, 3));
    // Oczekiwany wynik: 15

    // printf("Iteracyjnie: %d\n", mnozenie_iterative(4, 6));
    // printf("Rekurencyjnie: %d\n", mnozenie_recursive(4, 6));
    // Oczekiwany wynik: 24

    // printf("Iteracyjnie: %d\n", mnozenie_iterative(7, 0));
    // printf("Rekurencyjnie: %d\n", mnozenie_recursive(7, 0));
    // Oczekiwany wynik: 0


    /*
    =====================================================
    ZADANIE 5 - WYPISYWANIE MALEJACO
    =====================================================
    */

    // printf("Iteracyjnie: ");
    // wypisz_malejaco_iterative(5);
    // printf("\n");

    // printf("Rekurencyjnie: ");
    // wypisz_malejaco_recursive(5);
    // printf("\n");

    // Oczekiwany wynik: 5 4 3 2 1


    // printf("Iteracyjnie: ");
    // wypisz_malejaco_iterative(3);
    // printf("\n");

    // printf("Rekurencyjnie: ");
    // wypisz_malejaco_recursive(3);
    // printf("\n");

    // Oczekiwany wynik: 3 2 1


    /*
    =====================================================
    ZADANIE 6 - WYPISYWANIE ROSNACO
    =====================================================
    */

    // printf("Iteracyjnie: ");
    // wypisz_rosnaco_iterative(5);
    // printf("\n");

    // printf("Rekurencyjnie: ");
    // wypisz_rosnaco_recursive(5);
    // printf("\n");

    // Oczekiwany wynik: 1 2 3 4 5


    // printf("Iteracyjnie: ");
    // wypisz_rosnaco_iterative(3);
    // printf("\n");

    // printf("Rekurencyjnie: ");
    // wypisz_rosnaco_recursive(3);
    // printf("\n");

    // Oczekiwany wynik: 1 2 3


    /*
    =====================================================
    ZADANIE 7 - ILOCZYN CYFR
    =====================================================
    */

    // printf("Iteracyjnie: %d\n", iloczyn_cyfr_iterative(234));
    // printf("Rekurencyjnie: %d\n", iloczyn_cyfr_recursive(234));
    // Oczekiwany wynik: 24

    // printf("Iteracyjnie: %d\n", iloczyn_cyfr_iterative(1234));
    // printf("Rekurencyjnie: %d\n", iloczyn_cyfr_recursive(1234));
    // Oczekiwany wynik: 24

    // printf("Iteracyjnie: %d\n", iloczyn_cyfr_iterative(205));
    // printf("Rekurencyjnie: %d\n", iloczyn_cyfr_recursive(205));
    // Oczekiwany wynik: 0

    // printf("Iteracyjnie: %d\n", iloczyn_cyfr_iterative(7));
    // printf("Rekurencyjnie: %d\n", iloczyn_cyfr_recursive(7));
    // Oczekiwany wynik: 7

    // printf("Iteracyjnie: %d\n", iloczyn_cyfr_iterative(0));
    // printf("Rekurencyjnie: %d\n", iloczyn_cyfr_recursive(0));
    // Oczekiwany wynik: 0


    /*
    =====================================================
    ZADANIE 8 - LICZBA CYFR PARZYSTYCH
    =====================================================
    */

    // printf("Iteracyjnie: %d\n", liczba_cyfr_parzystych_iterative(123456));
    // printf("Rekurencyjnie: %d\n", liczba_cyfr_parzystych_recursive(123456));
    // Oczekiwany wynik: 3

    // printf("Iteracyjnie: %d\n", liczba_cyfr_parzystych_iterative(13579));
    // printf("Rekurencyjnie: %d\n", liczba_cyfr_parzystych_recursive(13579));
    // Oczekiwany wynik: 0

    // printf("Iteracyjnie: %d\n", liczba_cyfr_parzystych_iterative(2048));
    // printf("Rekurencyjnie: %d\n", liczba_cyfr_parzystych_recursive(2048));
    // Oczekiwany wynik: 4

    // printf("Iteracyjnie: %d\n", liczba_cyfr_parzystych_iterative(0));
    // printf("Rekurencyjnie: %d\n", liczba_cyfr_parzystych_recursive(0));
    // Oczekiwany wynik: 1


    /*
    =====================================================
    ZADANIE 9 - ZLICZANIE WYSTAPIEN CYFRY
    =====================================================
    */

    // printf("Iteracyjnie: %d\n", liczba_wystapien_iterative(122342, 2));
    // printf("Rekurencyjnie: %d\n", liczba_wystapien_recursive(122342, 2));
    // Oczekiwany wynik: 3

    // printf("Iteracyjnie: %d\n", liczba_wystapien_iterative(55555, 5));
    // printf("Rekurencyjnie: %d\n", liczba_wystapien_recursive(55555, 5));
    // Oczekiwany wynik: 5

    // printf("Iteracyjnie: %d\n", liczba_wystapien_iterative(1234, 9));
    // printf("Rekurencyjnie: %d\n", liczba_wystapien_recursive(1234, 9));
    // Oczekiwany wynik: 0

    // printf("Iteracyjnie: %d\n", liczba_wystapien_iterative(10020, 0));
    // printf("Rekurencyjnie: %d\n", liczba_wystapien_recursive(10020, 0));
    // Oczekiwany wynik: 3

    // printf("Iteracyjnie: %d\n", liczba_wystapien_iterative(0, 0));
    // printf("Rekurencyjnie: %d\n", liczba_wystapien_recursive(0, 0));
    // Oczekiwany wynik: 1


    /*
    =====================================================
    ZADANIE 10 - NAJWIEKSZA CYFRA
    =====================================================
    */

    // printf("Iteracyjnie: %d\n", najwieksza_cyfra_iterative(5832));
    // printf("Rekurencyjnie: %d\n", najwieksza_cyfra_recursive(5832));
    // Oczekiwany wynik: 8

    // printf("Iteracyjnie: %d\n", najwieksza_cyfra_iterative(123456));
    // printf("Rekurencyjnie: %d\n", najwieksza_cyfra_recursive(123456));
    // Oczekiwany wynik: 6

    // printf("Iteracyjnie: %d\n", najwieksza_cyfra_iterative(999));
    // printf("Rekurencyjnie: %d\n", najwieksza_cyfra_recursive(999));
    // Oczekiwany wynik: 9

    // printf("Iteracyjnie: %d\n", najwieksza_cyfra_iterative(4));
    // printf("Rekurencyjnie: %d\n", najwieksza_cyfra_recursive(4));
    // Oczekiwany wynik: 4

    // printf("Iteracyjnie: %d\n", najwieksza_cyfra_iterative(0));
    // printf("Rekurencyjnie: %d\n", najwieksza_cyfra_recursive(0));
    // Oczekiwany wynik: 0


    return 0;
}

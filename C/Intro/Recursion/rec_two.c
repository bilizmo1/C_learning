/*#include <stdio.h>
#include <stdbool.h>

bool czyPierwsza(int liczba, int dzielnik){ // 11 / 2 -> 3 11 -> 2,3,4,5,6,7,8,9,10 // 6 -2 
    
    // warunki bazowe
    // kiedy liczba nie jest pierwsza:

    if(liczba < 2){
        return false;
    }
    if(liczba == 2){
        return true;
    }
    if(liczba % dzielnik == 0){
        return false;
    }
    if(dzielnik * dzielnik > liczba){
        return true;
    }

    // krok rekurencji 

    return czyPierwsza(liczba, dzielnik + 1);

}

void wypisz_szostkowe(int liczba, int ograniczenie){
    if(liczba + 6 >= ograniczenie){
        return;
    }
    if(czyPierwsza(liczba, 2)  && czyPierwsza(liczba + 6 , 2)){
        printf("(%d , %d)\n", liczba, liczba + 6);
    }

    wypisz_szostkowe(liczba + 1, ograniczenie);
}









int main(void){
    int ograniczenie;
    printf("Podaj ograniczenie: ");
    if(scanf("%d", &ograniczenie) != 1){
        printf("Incorrect input");
        return 1;
    }
    if(ograniczenie <= 11){
        printf("Podaj wartosc wieksza od 11");
    }
    else{
        wypisz_szostkowe(5, ograniczenie);
    }

    return 0;
}*/

#include <stdio.h>
#include <stdbool.h>

bool sprawdz_cyfry(int liczba, bool byla_para){ // 11 / 2 -> 3 11 -> 2,3,4,5,6,7,8,9,10 // 6 -2 
    
    // warunki bazowe
    if(liczba < 10){ 
        return byla_para;
    }

 
    int prawa = liczba % 10; // 12345
    int lewa = (liczba /  10)%10;
    
    if(lewa == prawa){
        byla_para = true;
    }
    if (lewa > prawa) // 354
    {
        return false;
    }
    // krok rekurencji 
    

    return sprawdz_cyfry(liczba / 10, byla_para);

}

int main(void){
    int liczba;
    printf("Podaj liczbe: ");
    if(scanf("%d", &liczba) != 1){
        printf("Incorrect input");
        return 1;
    }
    bool wynik = sprawdz_cyfry(liczba, false);
    if(wynik == true){
        printf("Liczba spelnia kryteria");
    }
    else{
        printf("Liczba nie spelnia kryteriow");       
    }
    return 0;
}





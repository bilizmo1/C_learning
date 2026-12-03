#include <stdio.h>


// funkcja ktora oblicza sume liczb od 1 do n

// iteracyjne 

int sum_iterative(int n){
    int sum = 0;
    for (int i = 1 ; i <= n ; i++){
        sum = sum + i;
    }
    return sum;
}

// rekurencyjne
// a1 = 1
// suma_an = an + suma_an_1

int sum_recuresive(int n){
    // warunek bazowy/brzegowy
    if(n == 1) return n;

    // krok rekurencji
    return n + sum_recuresive(n-1);  // 3 -> 3 +3 -> 6

}


// silnia z liczby n 

// iteracyjna 

/*int silnia(int n){
    int wynik = 1;
    for(int i = 1 ; i <= n ; i++){
        wynik =  i * wynik;
    }
    return wynik;
}*/


// rekurencyjna 

int silnia(int n){
    if (n == 1){
        return n;
    }
    return n * silnia(n - 1);
}

// rekurencyjnie - ciag fibbonaciego 
// a1 = 1
// a2 = 1 
// an = an_1 + an_2
// 1 1 2 3 5 8 13 21 ... 

int fib(n){
    if(n == 1 || n == 2){
        return 1;
    }

    return fib(n - 1) + fib(n - 2);
}
// 

// rekurencyjnie sume cyfr danej liczby 
// 123 -> 6 
//12 
// 1
// 0
//

int suma_cyfr(int n){
    if(n == 0){
        return 0;
    }
    return (n % 10) + suma_cyfr(n / 10);
}


// rekurencyjnie oblicza liczbe cyfr w danej liczbie 
// 5234 5 ->5 
// 5244 + 1 
// 


int licznik_cyfr(int n){
    if(n < 10){ // (5) (9) -> 1
        return 1;
    }
    return licznik_cyfr(n  / 10) + 1;
}




int main(){
    printf("Podaj n: ");
    int number;
    scanf("%d", &number);
    
    int result = sum_iterative(number); 
    //int result = sum_recuresive(number);
    printf("Suma: %d", result);
    return 0;
}


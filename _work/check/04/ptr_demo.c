#include <stdio.h>
int main(void){
    int A = 3;
    int *x = &A;     // x przechowuje adres A
    *x = *x + 10;    // zmieniamy A przez wskaźnik
    printf("%d %d\n", A, *x);
    int B = 7, *y = &B;
    x = y;           // teraz x wskazuje na B
    *x = 100;
    printf("%d %d\n", A, B);
    return 0; }

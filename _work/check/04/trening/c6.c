#include <stdio.h>
int main(){
    int A, *x=&A, *y=x;
    scanf("%d", &A);
    *y = *x / 3;
    printf("%d\n", A * (*x));
    return 0; }

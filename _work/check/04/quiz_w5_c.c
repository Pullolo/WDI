#include <stdio.h>
int main(){
    int A=2, *x=&A, *y= x;
    scanf("%d", &A);
    (*x)*= *y;
    printf("%d\n", A*(*y));
    return 0; }

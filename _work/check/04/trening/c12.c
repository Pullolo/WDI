#include <stdio.h>
int main(){
    int A=2, B, *x=&B, *y=&A;
    scanf("%d", x);
    *y = *x / *y;
    B = B - A;
    printf("%d\n", (*x) * (*y));
    return 0; }

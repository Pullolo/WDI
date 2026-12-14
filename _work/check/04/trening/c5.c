#include <stdio.h>
int main(){
    int A=4, B, *x=&A, *y=&B;
    scanf("%d", y);
    if (B/A == 3) *x = B;
    else A = 0;
    printf("%d\n", *x + *y);
    return 0; }

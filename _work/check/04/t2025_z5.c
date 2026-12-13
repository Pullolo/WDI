#include <stdio.h>
int main(){
    int A=3, B, *x=&A, *y=&B;
    scanf("%d", y);
    if (B/A == 2*A)
         B= 20;
    else *y= 1;
    printf("%d\n", (*x)*(*y));
    return 0; }

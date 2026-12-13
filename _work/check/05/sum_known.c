#include <stdio.h>
int main(void){
    int n, x, i, sum;
    scanf("%d", &n);
    sum= 0;
    i= 0;
    while (i < n){
        scanf("%d", &x);
        sum+= x;
        i+= 1; }
    printf("%d\n", sum);}

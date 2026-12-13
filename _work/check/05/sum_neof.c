#include <stdio.h>
int main(void){
    int x, sum, n = 0;
    sum= 0;
    while (scanf("%d", &x) != EOF){
        sum+= x; n++; if (n > 20) { printf("petla nieskonczona? n>20, sum=%d\n", sum); return 1; } }
    printf("%d\n", sum);}

#include <stdio.h>
int main(void){
    int x, r;
    scanf("%d", &x);
    r= x < 0 ? -x : x;
    printf("%d\n", r);
    return 0; }

#include <stdio.h>
int main(void){
    int a, b, r;
    r = scanf("%d %d", &a, &b);
    printf("r=%d\n", r);
    r = scanf("%d", &a);
    printf("r=%d\n", r);
    r = scanf("%d", &a);
    printf("r=%d EOF=%d\n", r, EOF);
    return 0; }

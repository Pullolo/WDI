#include <stdio.h>
int main(void){
    if ( 1 == 2 < 1 )
        printf("TAK\n");
    else
        printf("NIE\n");
    printf("%d\n", 1 == 2 < 1);
    printf("%d\n", 2 < 1);
    printf("%d %d %d\n", 3 > 2 > 1, 0 == 0 < 1, 1 < 2 == 1);
    printf("%d %d\n", 5 > 4 > 3, 3 == 3 == 1);
    printf("%d\n", 2 + 3 * 4 % 5 - 6 / 4);
    printf("%d %d\n", 5 > 3, (5 > 3) + 1);
    printf("%d\n", !0 + !5);
    printf("%d\n", -7 / 2 * 2);
    printf("%d\n", 1 + 2 == 3);
    printf("%d\n", 2 > 1 && 1 > 2 || 3 > 2);
    return 0; }

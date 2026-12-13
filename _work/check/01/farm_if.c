#include <stdio.h>
int main(void){
    int H, L, g, c;
    scanf("%d", &H);
    scanf("%d", &L);
    g= 2*H - L/2;
    c= L/2 - H;
    if (g == 1)
        printf("1 goose\n");
    else
        printf("%d geese\n", g);
    if (c == 1)
        printf("1 cow\n");
    else
        printf("%d cows \n", c);
    return 0; }

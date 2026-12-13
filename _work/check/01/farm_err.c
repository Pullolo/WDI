#include <stdio.h>
int main(void){
    int H, L, g, c;
    scanf("%d", &H);
    scanf("%d", &L);
    if (H < 0){
        printf("Error: H <0 \n");
        return 0;}
    if (L < 0){
        printf("Error: L <0 \n");
        return 0;}
    g= 2*H - L/2;
    c= L/2 - H;
    printf("%d geese\n", g);
    printf("%d cows \n", c);
    return 0; }

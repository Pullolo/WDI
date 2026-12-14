#include <stdio.h>
int main(){
    union Real {
          float x;
          unsigned char y[4]; };
    union Real z;
    scanf("%f", &z.x);
    z.x-= 3;
    printf("%x, %x, %x, %x\n", z.y[3],z.y[2],z.y[1],z.y[0]);
    return 0; }

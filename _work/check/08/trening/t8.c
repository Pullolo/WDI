#include <stdio.h>
int main(){
    union Real {
          float x;
          unsigned char y[4]; };
    union Real z;
    z.x= -0.375;
    printf("%x, %x\n", z.y[3],z.y[2]);
    z.x= 100;
    printf("%x,%x,%x,%x\n", z.y[0],z.y[1],z.y[2],z.y[3]);
    return 0; }

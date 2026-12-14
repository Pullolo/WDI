#include <stdio.h>
int main(){
    union Real {
          float x;
          unsigned char y[4]; };
    union Real z;
    int K; scanf("%d", &K);
    z.x= K;
    z.x/= 8;
    z.x-= 1;
    printf("%x, %x, %x, %x\n", z.y[3],z.y[2],z.y[1],z.y[0]);
    return 0; }

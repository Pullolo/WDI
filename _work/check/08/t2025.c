#include <stdio.h>
int main(){
    union Real {
          float x;
          unsigned char y[4]; };
    union Real z;
    int K; scanf("%d", &K);
    z.x= 1.0/8 + 1.0/32 + 1.0/K;
    printf("%x, %x\n", z.y[2],z.y[3]);
    return 0; }

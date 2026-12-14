#include <stdio.h>
int main(){
    union Real {
          float x;
          unsigned char y[4]; };
    union Real z;
    int K; scanf("%d", &K);
    z.x= K/4.0 - 1;
    printf("%x, %x\n", z.y[3],z.y[2]);
    return 0; }

#include <stdio.h>
int main(){
    union Real {
          float x;
          unsigned char y[4]; };
    union Real z;
    int K; scanf("%d", &K);
    z.x= 30/K;
    printf("%x,%x,%x,%x\n", z.y[0],z.y[1],z.y[2],z.y[3]);
    return 0; }

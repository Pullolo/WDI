#include <stdio.h>
int main(){
    union Real { float x; unsigned char y[4]; };
    union Real z;
    int K, cnt=0;
    for (K=-100000; K<=100000; K++){
        if (K==0) continue;
        z.x= 1.0/8 + 1.0/32 + 1.0/K;
        if (z.y[2]==0x40 && z.y[3]==0x3e){ printf("K=%d -> %x,%x,%x,%x  x=%.10g\n", K, z.y[0],z.y[1],z.y[2],z.y[3], z.x); cnt++; }
    }
    printf("znaleziono: %d\n", cnt);
    K=32; z.x= 1.0/8 + 1.0/32 + 1.0/K;
    printf("K=32: %x,%x,%x,%x x=%g\n", z.y[0],z.y[1],z.y[2],z.y[3], z.x);
    return 0; }

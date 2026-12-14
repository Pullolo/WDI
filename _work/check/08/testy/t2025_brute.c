// Test 2025-12-19 zad. 4: brute-force po K
#include <stdio.h>
int main(){
    union Real { float x; unsigned char y[4]; };
    union Real z;
    long K; int cnt=0;
    for (K=-1000000; K<=1000000; K++){
        if (K==0) continue;
        z.x= 1.0/8 + 1.0/32 + 1.0/(int)K;
        if (z.y[2]==0x40 && z.y[3]==0x3e){ printf("K=%ld -> %x,%x,%x,%x  x=%.10g\n", K, z.y[0],z.y[1],z.y[2],z.y[3], z.x); cnt++; }
    }
    printf("znaleziono: %d\n", cnt);
    for (K=30; K<=34; K++){ z.x= 1.0/8 + 1.0/32 + 1.0/(int)K; printf("K=%ld: %x,%x,%x,%x  x=%.8g\n", K, z.y[0],z.y[1],z.y[2],z.y[3], z.x);}
    return 0; }

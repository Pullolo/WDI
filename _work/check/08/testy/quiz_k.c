#include <stdio.h>
int main(){
    union Real { float x; unsigned char y[4]; };
    union Real z; int K, cnt=0;
    for (K=-100000; K<=100000; K++){ if(!K) continue;
        z.x= 1.0/K;
        if (z.y[0]==0 && z.y[1]==0 && z.y[2]==0 && z.y[3]==0x3e){ printf("K=%d\n", K); cnt++; } }
    printf("znaleziono %d\n", cnt); }

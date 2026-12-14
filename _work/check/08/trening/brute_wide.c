// Szerszy brute-force dla zadan "jakie K" (K od -1000000 do 1000000)
#include <stdio.h>
int main(){
    union Real { float x; unsigned char y[4]; } z;
    int K;
    printf("t4:"); for (K=-1000000; K<=1000000; K++){ if(!K) continue; z.x=1.0/K; if(z.y[3]==0x3d && z.y[2]==0x80) printf(" %d", K);} printf("\n");
    printf("t5:"); for (K=-1000000; K<=1000000; K++){ if(!K) continue; z.x=1.0/2+1.0/K; if(z.y[2]==0x20 && z.y[3]==0x3f) printf(" %d", K);} printf("\n");
    printf("h1:"); for (K=-1000000; K<=1000000; K++){ if(!K) continue; z.x=30/K; if(z.y[0]==0&&z.y[1]==0&&z.y[2]==0x40 && z.y[3]==0x40) printf(" %d", K);} printf("\n");
    printf("h2:"); for (K=-1000000; K<=1000000; K++){ z.x=K; z.x/=8; z.x-=1; if(z.y[3]==0xbf&&z.y[2]==0x40&&z.y[1]==0&&z.y[0]==0) printf(" %d", K);} printf("\n");
    int c=0, mn=0, mx=0; for (K=-1000000; K<=1000000; K++){ if(!K) continue; z.x=1.0/K; if(z.y[3]==0x3d){ if(!c) mn=K; mx=K; c++;}} printf("h7: %d wartosci, od %d do %d\n", c, mn, mx);
    return 0; }

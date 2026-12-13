#include <stdio.h>
int main(){
    union Real {
        float x;
        unsigned char y[4];
    };
    union Real z;
    z.x= 4.0;
    printf("%g\n", z.x);
    printf("%x,%x,%x,%x\n", z.y[0],z.y[1],z.y[2],z.y[3]);
    z.x= 0.15625;
    printf("%g\n", z.x);
    printf("%x,%x,%x,%x\n", z.y[0],z.y[1],z.y[2],z.y[3]);
    z.x= 5.0;
    printf("%g\n", z.x);
    printf("%x,%x,%x,%x\n", z.y[0],z.y[1],z.y[2],z.y[3]);
    printf("sizeof z = %d\n", (int)sizeof z);
}

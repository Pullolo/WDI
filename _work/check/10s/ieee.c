#include <stdio.h>
#include <stdlib.h>
int main(int c, char**v){ union {float x; unsigned char y[4];} z; z.x = atof(v[1]); printf("%x, %x, %x, %x\n", z.y[0],z.y[1],z.y[2],z.y[3]); }

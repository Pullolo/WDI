#include <stdio.h>
int main(){
    union U  { float x; unsigned char y[4]; };
    struct S { float x; unsigned char y[4]; };
    union D  { double d; float f; };
    union U a; struct S b; union D c;
    printf("%d, %d, %d\n", sizeof a, sizeof b, sizeof c);
    return 0; }

#include <stdio.h>
void swap(int *a, int *b){ int *t; t = a; a = b; b = t; }
int main(){ int X=1, Y=2; swap(&X, &Y); printf("%d %d\n", X, Y); return 0; }

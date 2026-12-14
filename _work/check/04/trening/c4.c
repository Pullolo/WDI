#include <stdio.h>
void f(int a, int *b){ a = a + 1; *b = *b + a; }
int main(){ int x=1, y=10; f(x, &y); printf("%d %d\n", x, y); return 0; }

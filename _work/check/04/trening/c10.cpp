#include <stdio.h>
void f(int &a, int b){ a = a + b; b = 0; }
int main(){ int x=3, y=4; f(x, y); f(x, y); printf("%d %d\n", x, y); return 0; }

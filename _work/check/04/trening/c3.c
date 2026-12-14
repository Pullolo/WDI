#include <stdio.h>
int main(){ int a=1, b=2, *p=&a, *q=&b; p = q; *p = 5; printf("%d %d\n", a, b); return 0; }

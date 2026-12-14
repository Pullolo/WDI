#include <stdio.h>
int main(){ int A=5, *p=&A; *p = *p + 2; printf("%d\n", A); return 0; }

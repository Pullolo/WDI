#include <stdio.h>
int main(void){ for(int a=1;a<=9;a++) for(int b=1;b<=9;b++) if (10*(a/b) + a%b == 21) printf("a=%d b=%d\n",a,b); }

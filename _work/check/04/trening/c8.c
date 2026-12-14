#include <stdio.h>
int main(){ int t[3]={10,20,30}, *p=t; *p += 1; p++; *p += 5; printf("%d %d %d\n", t[0], t[1], t[2]); return 0; }

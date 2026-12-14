#include <stdio.h>
int main(){ int t[3]={4,8,15}, *p=t; (*p)++; *p++; printf("%d %d %d %d\n", t[0], t[1], t[2], *p); return 0; }

#include <stdio.h>
void swap(int *a, int *b){ int *t; t = a; a = b; b = t; }
int main(){
    int X=1, Y=2;
    swap(&X, &Y);
    printf("%d %d\n", X, Y);
    int t[3]={4,8,15}, *p=t;
    (*p)++;
    *p++;
    printf("%d %d %d %d\n", t[0], t[1], t[2], *p);
    return 0; }

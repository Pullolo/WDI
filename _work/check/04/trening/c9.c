#include <stdio.h>
void g(int a[], int n){ a[0] = n; n = 0; }
int main(){ int t[2]={1,2}, n=5; g(t, n); printf("%d %d %d\n", t[0], t[1], n); return 0; }

#include <stdio.h>
int steps(int n){ int k=0; while(n!=1){ n = n%2==0 ? n/2 : 3*n+1; k++; } return k; }
int main(void){ printf("6 -> %d\n", steps(6)); for(int n=1;n<=20;n++) printf("%d:%d ", n, steps(n)); printf("\n"); }

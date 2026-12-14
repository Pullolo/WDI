#include <stdio.h>
int main(void){ int F[10]; F[0]=1; F[1]=1;
  for (int i=2;i<10;i++) F[i]=F[i-1]+F[i-2];
  for (int n=0;n<10;n++) if (3*n+10==F[n]) printf("n=%d\n", n); }

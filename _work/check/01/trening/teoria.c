#include <stdio.h>
int main(void){ int x=7; int y=(x%2==0)?x/2:3*x+1; int F[100],k=6,n=2; F[0]=1;F[1]=1; while(k>=n){F[n]=F[n-1]+F[n-2];n+=1;}
printf("%d %d %d %d %d\n", 7%-2, y, F[k], 1/2, 5>3); }

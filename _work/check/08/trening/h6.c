#include <stdio.h>
#define N 3
double c(double x){
    double Sum=0, T;
    double num= 1.0;
    double den= 1.0;
    int i;
    for (i=1; i<=N; i++){
        T= num/den;
        Sum+= T;
        num*= -x*x;
        den*= (2*i-1)*(2*i);
    }
    return Sum;}
int main (){
    printf("%g\n", c(2));}

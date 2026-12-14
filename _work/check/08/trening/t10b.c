#include <stdio.h>
double p(double x, int n, double a[ ]){
    if (n == 0) return a[0];
    else return p(x, n-1, a)*x + a[n];
}
int main(){
    double a[]= {1e-300, 0, 0, 0, 0};
    printf("%g\n", p(1e100, 4, a));
    return 0; }

#include <stdio.h>
int Fib(int n){
    int F0, F1, F2, i;
    if (n < 0) return -1;
    F0= F1= 1;
    for(i= 2; i < n+1; i+= 1){
        F2= F0 + F1;
        F0= F1;
        F1= F2; }
    return F1; }
int FibW(int n){
    int F0, F1, F2, i;
    if (n < 0) return -1;
    F0= F1= 1;
    i= 2;
    while (i < n+1){
        F2= F0 + F1;
        F0= F1;
        F1= F2;
        i+= 1; }
    return F1; }
int main(){
    for (int n = 0; n < 10; n++) printf("%d:%d/%d ", n, Fib(n), FibW(n));
    printf("\n%d\n", Fib(5));
    int i, s = 0;
    for (i = 1; i <= 5; i++) s += i;
    printf("s=%d i=%d\n", s, i);
    for (i = 0; i < 5; i++);
    printf("pusty for: i=%d\n", i);
    int k = 0;
    for (i = 10; i > 0; i -= 3) { printf("%d ", i); k++; }
    printf("| k=%d i=%d\n", k, i);
    return 0; }

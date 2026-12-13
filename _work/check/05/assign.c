#include <stdio.h>
int main(void){
    int n= 2;
    printf(":  %d\n", n);
    printf(":: %d\n", n+= 1);
    printf(":::%d\n", n);
    n = 2;
    printf(":  %d\n", n++);
    printf(":: %d\n", n);
    printf(":::%d\n", ++n);
    int a, b, c;
    a = b = c = 7;
    printf("a=%d b=%d c=%d\n", a, b, c);
    int x = 5, y;
    y = x++ + 10; printf("y=x++ + 10: y=%d x=%d\n", y, x);
    x = 5; y = ++x + 10; printf("y=++x + 10: y=%d x=%d\n", y, x);
    x = 5; y = x-- * 2; printf("y=x-- * 2: y=%d x=%d\n", y, x);
    x = 5; y = --x * 2; printf("y=--x * 2: y=%d x=%d\n", y, x);
    x = 10; y = (x += 5) * 2; printf("y=(x+=5)*2: y=%d x=%d\n", y, x);
    x = 7; x %= 3; printf("x %%= 3: x=%d\n", x);
    x = 17; x /= 5; printf("x /= 5: x=%d\n", x);
    x = 3; x *= x + 1; printf("x *= x+1: x=%d\n", x);
    int k = 0;
    if (k = 0) printf("tak\n"); else printf("if (k = 0) -> falsz, k=%d\n", k);
    if (k = 5) printf("if (k = 5) -> prawda, k=%d\n", k);
    int t[5] = {0,0,0,0,0}, i = 0;
    t[i++] = 10; t[i++] = 20; t[++i] = 40;
    printf("t = %d %d %d %d %d, i=%d\n", t[0], t[1], t[2], t[3], t[4], i);
    int s = 0;
    for (i = 0; i < 4; i++) s += i++;
    printf("s=%d i=%d\n", s, i);
    return 0; }

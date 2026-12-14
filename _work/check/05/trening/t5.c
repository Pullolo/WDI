#include <stdio.h>
struct P {int a; int b;};
typedef struct P Para;
int main(){ Para t = {3, 4}, u;
  t.a = t.a * t.b; u = t; u.b = u.a - t.b;
  printf("%d %d %d\n", t.a, t.b, u.b); return 0; }

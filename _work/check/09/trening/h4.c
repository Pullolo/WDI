#include <stdio.h>
int main(){
  int t;
  char last = '?';
  while ((t = getchar()) != EOF) {
    if ('a' <= t && t <= 'z') t = t - ('a' - 'A');
    if (t != ' ' && t != '\n') last = (char)t;
    putchar(t);
  }
  putchar(last);
  putchar('\n');
  return 0; }

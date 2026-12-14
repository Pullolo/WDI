#include <stdio.h>
#include <string.h>
int main(){
  char T[] = "Ala ma";
  T[3] = '\0';
  printf("%d %d %s|\n", (int)strlen(T), (int)sizeof T, T);
  return 0; }

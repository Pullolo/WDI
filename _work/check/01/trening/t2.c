#include <stdio.h>
int main(void){
  int a[] = {1, 2, 3, 4, 5, 6};
  printf("%d %d %d\n", (int)sizeof a, (int)(sizeof a / sizeof a[0]), (int)sizeof a[0]);
  return 0; }

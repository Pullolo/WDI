#include <stdio.h>
int Top=99, Stack[100];
void push (int e){
     Top -= 1;
     Stack[Top] = e;
     return;}
int pop (){
     int e;
     e= Stack[Top];
     Top= Top + 1;
     return e;}
int main(){
     int x, y;
     scanf("%d", &x);
     scanf("%d", &y);
     push(x);
     push(y);
     printf("%d\n", pop());
     printf("%d\n", pop());}

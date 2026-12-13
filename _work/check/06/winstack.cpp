#include <cstdio>
#define MAX 100
class Stack{
protected:
    int Top, S[MAX];
public:
    void push (int e){
        S[--Top]= e;
        return; }
    int pop (){
        return S[Top++]; }
    bool empty(){
        return Top == MAX; }
    Stack(){
        Top= MAX; }
};
class WindowStack: public Stack{
protected:
    int Window;
public:
    void Start(){
        Window= Top;
        return; }
    int LookUp(){
        return S[Window++];}
    bool Bottom(){
        return Window == MAX;}
    WindowStack(){
        return;}
};
int main(){
    int x;
    WindowStack s;
    while(scanf("%d",&x) != EOF)
        s.push(x);
    s.Start();
    printf("%d  ", s.LookUp());
    printf("%d\n", s.LookUp());
    while(!s.empty())
        printf("%d  ",s.pop());
    printf("\n"); }

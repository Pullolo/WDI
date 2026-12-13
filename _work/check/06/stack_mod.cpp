#include <cstdio>
class Stack{
    static constexpr int MAX= 10;
    inline static int Top= MAX;
    inline static int S[MAX];
public:
    static void push(int e){
        S[--Top]= e; }
    static int  pop(){
        return S[Top++]; }
    static bool empty(){
        return Top == MAX;}
};
int main(void){
    int x;
    while (scanf("%d", &x) == 1)
        Stack::push(x);
    while (!Stack::empty()){
        x= Stack::pop();
        printf("%d  ", x); }
    printf("\n"); }

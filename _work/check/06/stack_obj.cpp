#include <cstdio>
class Stack{
    int MAX, Top, *S;
public:
    void push (int e){ S[--Top]= e; }
    int  pop ()      { return S[Top++]; }
    bool empty()     { return Top == MAX; }
    Stack(int max){ Top= MAX= max;
                    S= new int[max]; }
    ~Stack(){ delete[] S; }
};
int main(void){
    int x;
    Stack small(10);
    Stack *big = new Stack(1000);
    while (scanf("%d", &x) == 1){
        small.push(x);
        (*big).push(10*x);
    }
    while (!small.empty()){
        x= small.pop();
        printf("%d ", x); }
    printf("\n");
    while (!big->empty())
        printf("%d ", big->pop());
    printf("\n");
    delete big;
}

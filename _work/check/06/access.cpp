#include <cstdio>
class A{
private:   int pr;
protected: int pt;
public:    int pu;
    A(){ pr= 1; pt= 2; pu= 3; }       // w klasie A: wszystko dostępne
};
class B: public A{
public:
    int f(){ return pt + pu; }        // OK: protected i public
#ifdef ERR1
    int g(){ return pr; }             // BLAD: private klasy A
#endif
};
int main(){
    B b;
    printf("%d %d\n", b.f(), b.pu);   // OK: 5 3
#ifdef ERR2
    printf("%d\n", b.pt);             // BLAD: protected z zewnatrz
#endif
#ifdef ERR3
    printf("%d\n", b.pr);
#endif
}

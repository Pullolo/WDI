import math
x= 0.4; y= 7.5
print(x*y)
x= 6.626*10-34
print(x)
x= 6.626e-34
print(x)
a= 3e-1; b= 4e-1
r= math.sqrt(a*a + b*b)
print(r, a*a+b*b)
a= 10.0 / 4
b= 10   / 4
print(a, b)
print(10//4, -7//2, -7%2, 10.0//4, type(10/5), 10/5)
A= 3e-200; B= 4e-200; C= 1e200
m= C*math.sqrt(A*A + B*B)
print("m=", m)
m= C*A*math.sqrt(1 + (B/A)*(B/A))
print("m=", m)
# F / Finished
print("F", end="")
x= 1.0; n=0
while x > 0.0:
    x= x / 10; n+=1
print("inished")
print("iteracji", n)
y=1.0; last=0
while y>0: last=y; y/=10
print("ostatnie niezerowe", last)
# 0.1 sumowanie
s=0.0
for i in range(10): s+=0.1
print(s, s==1.0, 0.1+0.2, 0.1+0.2==0.3)
print(1e308*10, -1e308*10, 1e-320, 5e-324, 5e-324/2)
print(20202020202020202020 % 808)
print(x - 200e-2 - 0.2e2 if False else 22 - 200e-2 - 0.2e2)

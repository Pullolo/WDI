class A:
    def __init__(self):
        self.pu = 1      # publiczne
        self._pt = 2     # "chronione" - tylko umowa
        self.__pr = 3    # "prywatne" - Python zmienia nazwę na _A__pr
a = A()
print(a.pu, a._pt)
try:
    print(a.__pr)
except AttributeError as e:
    print("AttributeError:", e)
print(a._A__pr)

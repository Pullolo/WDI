print("== slajd 49-51")
data= [{"Id": 0}]*10
data[0]["Id"]= 1
print(data[0]["Id"])
data[1]["Id"]= 2
print(data[0]["Id"])
print(data[1]["Id"])
print("== W6 slajd 23 lewy")
data= [0]*10
print(data[0]); print(data[1]); print(data[2]); print("-----")
data[1]= 1
print(data[0]); print(data[1]); print(data[2])
print("== W6 slajd 23 prawy")
data= [{"Id": 0}]*10
print(data[0]["Id"]); print(data[1]["Id"]); print(data[2]["Id"]); print("-----")
data[1]["Id"]= 1
print(data[0]["Id"]); print(data[1]["Id"]); print(data[2]["Id"])
print("== W6 slajd 24")
data= [{"Id": 0}]*10
print(data[0]["Id"]); print(data[1]["Id"]); print(data[2]["Id"]); print("-----")
data[1]= {"Id": 1}
print(data[0]["Id"]); print(data[1]["Id"]); print(data[2]["Id"])
print("== naprawa: list comprehension")
data= [{"Id": 0} for _ in range(10)]
data[0]["Id"]= 1
data[1]["Id"]= 2
print(data[0]["Id"], data[1]["Id"], data[2]["Id"])
print("== naprawa: petla z copy")
import copy
wzor = {"Id": 0}
data = []
for k in range(10):
    data.append(copy.copy(wzor))
data[0]["Id"]= 1
data[1]["Id"]= 2
print(data[0]["Id"], data[1]["Id"], wzor["Id"])
print("== alias prosty")
a = {"Born": 1879, "Cash": 0}
b = a
b["Born"] = 2000
print(a["Born"], a is b)
c = a.copy()
c["Born"] = 1900
print(a["Born"], c["Born"], a is c)
print("== shallow vs deep")
a = {"Name": "Ala", "Marks": [5, 4]}
s = copy.copy(a)
d = copy.deepcopy(a)
s["Marks"].append(3)
d["Marks"].append(2)
s["Name"] = "Ola"
print(a["Name"], a["Marks"], s["Marks"], d["Marks"])
print("== int immutable")
x = 5
y = x
y += 1
print(x, y)
print("== macierz")
m = [[0]*3]*3
m[0][0] = 7
print(m)
m = [[0]*3 for _ in range(3)]
m[0][0] = 7
print(m)
print("== slownik podstawy")
Einstein= {"Born": 0, "Cash": 0}
Einstein["Born"]= 1879
print(Einstein["Born"])
Einstein["Name"] = "Albert"
print(Einstein, len(Einstein), "Cash" in Einstein, "Age" in Einstein)
for k in Einstein:
    print(k, Einstein[k])
try:
    print(Einstein["Age"])
except KeyError as e:
    print("KeyError", e)
print(Einstein.get("Age", -1))
print("== test assignment python")
S = [ {"Id": 10, "PLN": 4200, "Persn": 7},
      {"Id": 20, "PLN": 3000, "Persn": 3},
      {"Id": 30, "PLN": 3000, "Persn": 2},
      {"Id": 40, "PLN": 2200, "Persn": 2},
]
j= 0
while not (S[j]["PLN"] // S[j]["Persn"] > 900):
    j+= 1
print(S[j]["Id"])

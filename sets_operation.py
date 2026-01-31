set1 = {1,"4","7"}
set1.add(9)
print(set1)
set1.discard("4")
print(set1)
a = {1,2,3,8}
b = {4,5,3,2}
c = a.union(b)
d = a.intersection(b)
print(d)
print(c)
print(type(c))
print(a.difference(b))
print(a.symmetric_difference(b))
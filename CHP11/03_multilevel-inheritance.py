class employee:
  a = 1

class programmer(employee):
  b = 2

class coder(programmer):
  c = 3

o = employee()
print(o.a , o.b , o.c) # this will give error because employee class does not have b and c

p = programmer()
# print(p.a , p.b , p.c) # this will give error because programmer class does not have c
c = coder()
print(c.a , c.b , c.c) # this will give all values because coder class has a , b and c
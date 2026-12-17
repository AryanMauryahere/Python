class employee:
  def __init__(self):
    print("This is employee class")
  a = 1

class programmer(employee):
  def __init__(self):
    print("This is programmer class")
    super().__init__() #this will call the constructor of employee class
  b = 2

class coder(programmer):
  def __init__(self):
    super().__init__()
    print("This is coder class") #only the coder class constructor will be called because it is the last class in the inheritance chain
  c = 3

o = employee()
print(o.a)

p = programmer()
print(p.a , p.b )

c = coder()
print(c.a , c.b , c.c) 
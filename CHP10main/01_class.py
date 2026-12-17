class Employee:
  Language = "Python"
  salary = 10000
  @staticmethod
  def greet():
    print("hello")

aryan = Employee()
aryan.name = "Aryan"
print(aryan.name , aryan.Language , aryan.salary)

rohan = Employee()
rohan.name = "Rohan"
print(rohan.name , rohan.Language , rohan.salary)
aryan.greet()

# name is instance attribute, it is unique for each object of the class
# language and salary are class attributes, it is same for all the objects of the class
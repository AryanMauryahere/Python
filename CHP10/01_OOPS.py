class Employee:
  name = "Aryan"
  Language = "Python"
  salary = 10000

aryan = Employee()
print(aryan.name , aryan.Language , aryan.salary)

a1 = Employee()
print(a1.name , a1.Language , a1.salary)

class Student:
  college_name = "ABCD college" #class attribute, it is same for all the objects of the class
  def __init__(self, name, age): #constructor with arguments, self is a fix argument and the rest arguments are used to add a unique persom object
    # print("Adding new students...")
    self.name = name #instance attribute
    self.age = age

  def welcome(self):
    print("Hello")

s1 = Student("Neha" , 23)
print(s1.name , s1.age , s1.college_name)

s2 = Student("Aryan" , 19) 
print(s2.name , s2.age, Student.college_name)

s1.welcome()
#name, age instance attributes hai object k
# college name same higa sb students k liye toh it would be a class attribute
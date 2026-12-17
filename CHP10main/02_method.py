class Employee:
  salary = 12000
  language = "py"
  def __init__(self , name , language , salary): #dunder method which is automatically called
    self.name = name
    self.language = language
    self.salary = salary
  
    print("Hello")

# aryan = Employee()
# print(aryan.salary , aryan.language)

rohan = Employee("rohan", "python" , 1000)
print(rohan.name , rohan.salary , rohan.language)
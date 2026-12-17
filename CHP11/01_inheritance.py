class Employee:
  company = "TCS"
  def show(self, name , salary):
    self.name = name
    self.salary = salary
    print(f"The name is {self.name} , the salary is {self.salary}")

# class programmer:
#   company = "TCS infotech"
#   def show(self):
#     print(f"The name is {self.name} , the salary is {self.salary} and the language is {self.language}")
#   def showLanguage(self):
#     print(f"The language is {self.language}")

# to avoid this multiple lines of code we use inherrritance

class programmer(Employee):
   company = "TCS infotech"
   def showLanguage(self, language ):
     self.language = language
     print(f"The language is {self.language}")


a = Employee()
b = programmer()
print(a.company , b.company)
a.show("Ravi", 10000)
b.show("Ravi", 10000)
b.showLanguage("Python")

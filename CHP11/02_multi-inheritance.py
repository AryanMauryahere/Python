class Employee:
  company = "TCS"
  def show(self, name , salary):
    self.name = name
    self.salary = salary
    print(f"The name is {self.name} , the salary is {self.salary}")

class coder:
  language = "Python"
  @staticmethod
  def printLanguage():
    print(f"The language is {coder.language}")

class programmer(Employee, coder):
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
b.printLanguage()
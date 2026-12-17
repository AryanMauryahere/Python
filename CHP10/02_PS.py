class student:
  def __init__(self , name , marks):
    self.name = name
    self.marks = marks
  def calc_avg(self):
    sum = 0 
    for items in self.marks:
      sum += items
    print("Average marks of " , self.name , "is" , sum/len(self.marks))

    #Decaorator function or static method
  @staticmethod
  def hello(): # bina self k bhi hum function ko call kr skte h
    print("Hello")

s1 = student("Aryan", [99, 99, 99])
s1.calc_avg()
# print(s1.name , s1.marks)
s2 = student("Tony", [99, 99, 99])
s2.calc_avg()

s1.hello()
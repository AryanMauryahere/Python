# # class student:
# #   def __init__(self , name):
# #     self.name = name

# # s1 = student("aryan")
# # print(s1.name)
# # del s1.name
# # print(s1.name) # error as the name attributr is deleted is deleted



# class account:
#   def __init__(self, acc_no , acc_pass):
#     self.__acc_no = acc_no
#     self.__acc_pass = acc_pass

#   def show_pass(self):
#     print(self.__acc_no , self.__acc_pass) 

# Acc1 = account("12345" , "abcd")
# # print(Acc1.acc_no)
# # print(Acc1.acc_pass)
# Acc1.show_pass() # it is inside the class of account that is why it can be accessed 

# ## we use 2 underscore to make the attribute private and then it cannot be accessed out of the class



class car:
  @staticmethod
  def __init__():
    print("car started")

  @staticmethod
  def __init__():
    print("Car stopped.")


class toyota(car):
  @staticmethod
  def __init__():
    print("This is a toyota car")

class fortuner(toyota):
  @staticmethod
  def __init():
    print("This is a Fortuner")




c = car()
c2 = toyota()
c3 = fortuner()

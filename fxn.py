#fxn to find len of a list 

def len_list(lst):
  return len(lst)

a = [1, 2, 3, 4, 5]
print(len_list(a))

def print_list(lst):
  print(lst)
  return lst

print_list(a)

# def factorial(n):
#   for i in range(1, n):
#     number = n*(n-i)
#     print(number)
#     return number * factorial(n-1)

# factorial(5)

def factorial(n):
  if (n == 0):
    return 1
  else:
    return n * factorial(n-1)

print(factorial(5))
# #reccursive fxn

# def show(n):
#   if (n == 0):
#     return
#   print(n)
#   show(n - 1)

# show(5)


# def fact(n):
#   if(n == 1 or n == 0):
#     return 1
#   return n * fact(n - 1)

# print(fact(5))


# def add(n):
#   if(n == 0):
#     return 0
#   return n + add(n - 1)

# print(add(5))

# def print_list(list, idx=0):
#   if (idx == len(list)):
#     return
#   print(list[idx], end=" ")
#   print_list(list, idx+1)

# names = ["aryan", "neha", "mummy", "papa"]
# print_list(names)

#practice set

def pattern(n):
  for i in range(1, n+1):
    print("*"*n)
    return pattern(n-i)

pattern(3)

def multi_table(n):
  for i in range(1, 11):
    print(f"{i} x {n} = {i*n}")

multi_table(3)

# f = open("CHP9/file.txt" , "a")

# f.write("\n2")
# f.close()


# f = open("CHP9/file.txt" , "r")

# r = f.read()
# print(r.lower())
# f.close()

# string = "Aryan is a good boy"

# a = open("CHP9/myfile.txt", "w")
# a.write(string)

# a.close()

# a = open("CHP9/myfile.txt")
# lines = a.readlines()
# print(lines, type(lines))
# a.close()


# with statement

with open("CHP9/file.txt") as f:
  print(f.read())
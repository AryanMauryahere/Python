with open("CHP9/poems.txt") as a:
  content = a.read()
  if ("aryan" in content):
    print("yes aryan is in the file")
  else:
    print("aryan is not in the file")
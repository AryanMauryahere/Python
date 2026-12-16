# word = "Donkey"

# with open("CHP9/fileDonkey.txt" , "r") as a:
#   content = a.read()

# contentNew = content.replace(word, "######")
# with open("CHP9/fileDonkey.txt" , "w") as a:
#   a.write(contentNew)


# using list

word = ["Donkey", "bad", "poor", "rich"]

with open("CHP9/fileDonkey.txt" , "r") as a:
  content = a.read()

for item in word:
  content = content.replace(item, "#" * len(item))

with open("CHP9/fileDonkey.txt" , "w") as a:
  a.write(content)
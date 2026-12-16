score = 2

with open("CHP9/score.txt") as a:
  hiscore = int(a.read())

  if (score > hiscore) :
    with open("CHP9/score.txt", "w") as a:
      a.write(str(score))
      print("you have beaten the high score")
  else:
    print("can not beat the high score")
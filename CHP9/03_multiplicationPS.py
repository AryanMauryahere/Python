
def multiplication_table(n):
  with open(f"Multiplication-table/table-{n}", "w") as a:
    a.write(table_calc(n))

def table_calc(n):
  table = ""
  for i in range(1, 11):
    table += f"{n} X {i} = {i*n} \n"
  return table

for i in range(2 , 21):
  multiplication_table(i)
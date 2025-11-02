rowsize=int(input("enter rows "))
if rowsize%2==0:
  halfdi=int(rowsize/2)

else :
  halfdi=int(rowsize/2)+1

space=halfdi-1
num=1
for i in range(1,halfdi+1):
  for j in range(1,space+1):
    print(end=" ")
  space=space-1
  num=1
  for j in range(2*i-1):
    print(end=str(num))
    num=num+1
  print()
space=1  

for i in range(1,halfdi):
  for j in range(1,space+1):
    print(end=" ")
  space=space+1
  num=1
  for j in range(1,2*(halfdi-i)):
    print(end=str(num))
    num=num+1
  print()

  
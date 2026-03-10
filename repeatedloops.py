print("half pyramid of stars")
n=int(input("enter number of rows"))
for i in range(n):
    for j in range(i+1):
        print("*",end="")
    print()


#activity 2 floyd triangle

rows=int(input("please enter the num of rows"))
number=1
print("floyd triangle")
for i in range(1,rows+1):
    for j in range(1,i+1):
        print(number,end=" ")
        number=number+1
    print()

#activity 3 DIAMOND PATTERN

row=int(input("no of rows pls"))
if row%2==0:
    halfdiamond=int(row/2)
else:
    halfdiamond=int(row/2)+1
space=halfdiamond-1
for i in range(1,halfdiamond+1):
    for j in range(1,space+1):
        print(end=" ")
    space=space-1
    number=1
    for j in range(2*i-1):
        print(end=str(number))
        number=number+1
    print()
space=1
for i in range(1,halfdiamond):
    for j in range(1,space+1):
        print(end=" ")
    space=space+1
    number=1
    for j in range(1,2*(halfdiamond-i)):
        print(end=str(number))
        number=number+1
    print()
        
    
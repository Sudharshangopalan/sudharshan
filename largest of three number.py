n1=int(input("enter your number1:"))
n2=int(input("enter your number2:"))
n3=int(input("enter your number3:"))
if n1>n2 and n1>n3:
    print(n1,"is the largest number")
elif n2>n3 and n2>n1:
    print(n2,"is the largest number")
else:
    print(n3,"is the largest number")

num1=int(input("enter your num1:"))
num2=int(input("enter your num2:"))
operator=input("enter your operator:")
if operator=="+":
    print("sum is ",num1+num2)
elif operator=="-":
    print("Difference",num1-num2)
elif operator=="*":
    print("multiply",num1*num2)
elif operator=="//":
    print("floor division",num1//num2)
else:
    print("please select valid operator")

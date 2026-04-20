marks=int(input("enter your marks:"))
if marks>=95:
    print(marks,"is A grade")
elif marks>=80 and marks<95:
    print(marks,"is B grade")
elif marks>=65 and marks<80:
    print(marks,"is C grade")
elif marks>=50 and marks<65:
    print(marks,"is D grade")
elif marks>=35 and marks<50:
    print(marks,"is E grade")
else:
    print(marks,"is Fail")

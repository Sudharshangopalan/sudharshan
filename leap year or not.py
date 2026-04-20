year=int(input("enter your year:"))
if year%4==0 or year%400==0 or year%100!=0:
    print(year,"year is leap year")
else:
    print(year,"year is not leap year")

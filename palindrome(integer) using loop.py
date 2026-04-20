n=int(input("enter your number:"))
t=n
r=0
while t>0:
    d=t%10
    r=r*10+d
    t=t//10
if r==n:
    print(n,"is palindrome")
else:
    print(n,"is not palindrome")

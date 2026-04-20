cha=input("enter your character:")
if (cha>="a" and cha<="z") or (cha>="A" and cha<="Z"):
    print(cha,"is alphabet")
elif (cha>="0" and cha<="9"):
    print(cha,"is digit")
else:
    print(cha,"is specail character")

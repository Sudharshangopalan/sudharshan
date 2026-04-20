rows=int(input("enter your rows:"))

for i in range(1,rows+1):
    for j in range(1,i):
        print(chr(63+i),end="")
    print()

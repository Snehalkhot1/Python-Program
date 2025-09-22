n=int(input("Enter any number :"))
noofstar=4
space=n-1
for i in range(1,4,-1):
    for j in range(i):
        print("*",end="")
    print()
    noofstar-=1
    space-=1

   
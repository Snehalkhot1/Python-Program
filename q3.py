n=int(input("Enter any Number :"))
noofstar=1
space=n-1
for i in range(n):
    for j in range(space):
        print(" ",end="")
    for i in range(noofstar):
        print("*",end="")
    print()
    noofstar+=2
    space-=1
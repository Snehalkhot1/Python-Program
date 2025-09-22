

# for i in range(0,6):
#     if i==1:
#         for j in range(5):
#             print("*",end=" ")
#         print()
#     else:
#         for j in range(0,4):
#             print(" ",end=" ")
#         for j in range(0,1):
#             print("*",end="")
#         print()

for i in range(1,6):
    for j in range(1,8):
        if((i==1 or i==5)and j==5):            
            print("*",end="")
        elif((i==2 or i==4)and j==6):
            print("",end="")    
        elif(((j+2)%2!=0 or j==1 or j==6)and i==3):
            print("*",end="")
        else:
            print("",end="")
        print()            
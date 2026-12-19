# printing some different patters

# SQUARE
for x in range(6):
    for y in range(6):
        print("*", end=" ")

    print()  


for i in range(6):
    for j in range(i,6):
        print("*", end=" ")
    print()          


for i in range(6):
    for j in range(i,6):
        print(" ",end="")
    for k in range(i):
        print("*", end=" ")
    print()            


# printing numbers patterns


for i in range(6):
    for j in range(6):
        print(j,end=" ")
    print()    

# working with list in python

#syntax for creating list
data=[]
print(data)
data.append(10)
data.append(20)

print(data)
# finding the length fot the list 
print(len(data))

data.append(30)
data.append(40)
data.append(50)
print(len(data))
for d in data: 
    print(d,end=" ")


# pop operations
data.pop()
print(len(data))
# length of i=list is decrease now by one
print(data)    

#inserting an element in a certain index
data.insert(5,1001)
print(data)
data.extend([11,1,1,1,2,2,3,3,4])
print(data)
print(len(data))

# eltering vale at index using index value
data[0]=1010
print(data)
print(len(data))

#cearing the entries list simply emptied

data.clear()
print(len(data))
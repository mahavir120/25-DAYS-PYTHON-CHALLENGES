#workign with the dictdata values
dictdata={"name":"coding amster", "age":34}
print(dictdata)
# finding all the keys of the dict
print(dictdata.keys())
# finding the values of the dicts using the values() mehtod
print(dictdata.values())
for value in dictdata.values():
    print(value)

dictdata["salary"]=29000;
dictdata["address"]="jamshedpur"
print(dictdata)    

# a list inside a dict

listdict={1:[1,2,2,2,2,3],"names":["mohan","sohan","vikash"]}
print(listdict)
keys = ('key1', 'key2', 'key3')
value = [1,2,3]
info = dict.fromkeys(keys, value)
print(info)

info_dict = {
    "name" : "john",
    21 : "age",
    3.14 : "pi",
    True : "isValid"
}

print(f"{info_dict['name']}")
print(f"{info_dict[21]}")
print(f"{info_dict[3.14]}")
print(f"{info_dict[True]}")
print()
print(f"{info_dict.get('addr')}")
print(f"{info_dict.keys()}")
print()

#Looping
counter = 0
for key in info_dict:
    counter += 1
    if counter == len(info_dict):
        print(key)
    else:
        print(key, end = "-")
print()
#Using items
for item in info_dict.items():
    print(f"Key: {item[0]} -> Value: {item[1]}")
print()
#Using Key, Value
for key, val in info_dict.items():
    print(f"Key: {key} -> Value: {val}")
print()

print()
print(info_dict.values())
print(info_dict.items())
print()

#Tuples
myTuple = (1, 2, 3)
result = myTuple
print(result[0])
print(result[1])
print(result[2])
print()

tuplee = ('name', 'john')
a, b = tuplee
print(a)
print(b)
print()

#Nested Dictionary

infos = {
    "student1" : {"name" : "juan", "age" : 25},
    "student2" : {"name" : "john", "age" : 22},
}
infos['student1']['name'] = 'caleb'
print(f"{infos['student1']['name']}")
print(f"{infos['student2']['name']}")
print()


#Adding items to a dictionary
infoo = {
    "name" : "juan",
    "age" : 25
}

infoo['addrr'] = 'urdaneta'
infoo.update({"course" : "BSIT", "name" : "john"})
print(infoo)
print()

#Removing Items from a dictionary
infoo.pop("age")
removed = infoo.pop('name')
removes = infoo.pop("addr", "urda") #for KeyError
removess = infoo.popitem() #Removes Last Item
remover = infoo.clear() #Removes all the items



print(infoo)
print(removed)
print(removes)
print(removess)
print(remover)













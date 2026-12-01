#List

myList1 = [1,2,3]
myList2 = list()

#Accessing List Element

##Single Index
fruits = ["apple", "banana", "cherry"]
print(fruits[0])
print(fruits[-1])

##Range of index
fruit = ["apple","banana","cherry","kiwi","mango","orange","melon"]
print(fruit[0:6:2])

#Checking of a List Element

if "apple" in fruits:
    print("apple exist")

#Adding a List Element
    
##Append

myListt = []
myListt.append(1)
myListt.append("apple")
print(myListt)

##Insert
myListt.insert(0,9)
myListt.insert(2,"a")
print(myListt)

##Extend
scores = {"a" : 4, "b" : 5}
myList1.extend(scores.values())
print(myList1)

## + operator
score = [4, 5]
grades = [6, 8, 7]
myList = myList1 + score + grades
print(myList)

#Updating List

##Change a value of a specific item, refer to the index number
myLisst = [1, 2, 3]
myLisst[0] = 5
print(myLisst)

##Change value of itmes to the range of indexes
myL = [5, 2, 3, 1, 4]
myL[0:3] = [7,8]
print(myL)

#Removing List Statement

##Remove
#Sample 1
myLi = ["a","b","c"]
myLi.remove("b")
print(myLi)
#Sample 2
if "e" in myLi:
    myLi.remove("e")
print(myLi)

##Pop
myLis = ["a","b","c"]
myLis.pop(1)
removed = myLis.pop()
print(myLis)
print(removed)

##Clear (Removes all the list elements)
myLis.clear()



#Looping a List
##Sample 1
myLii = ["a","b","c"]
for elem in myLii:
    if elem == myLii[-1]:
        print(elem, end="")
    else:
        print(elem, end=",")

print()
##Sample 2
for index in range(len(myLii)):
    print(myLii[index])

#Sorting a List
    
#Ascending Sort
##sort()
myLiis = ["b","c","a","A","C","B"]
myLiis.sort()
print(myLiis)
print()
##sorted()
newList = sorted(myLiis)
print(newList)

#Descending Sort
##Sample 1
myLisst = ["b","c","a","A","C","B"]
myLisst.sort(reverse = True)
print(myLisst)
##Sample 2
newLiss = sorted(myLisst, reverse = True)
print(newLiss)

#Case Sensitive
##Sample 1
myLisz = ["b", "c", "a", "A", "C", "B"]
myLisz.sort(reverse = True, key = str.lower)
print(myLisz)
##Sample 2
myLiszs = ["b", "c", "a", "A", "C", "B"]
newLisz = sorted(myLiszs, reverse = True , key = str.lower)
print(newLisz)

#Reverse a List
myLizt = ["b", "c", "a", "A", "C", "B"]
myLizt.reverse()
print(myLizt)

#Counting occurence
points = [9, 4, 3, 2, 1, 9, 9, 9]
print(points.count(9))
#Finding Index
print(points.index(9))
print(points.index(9, 5))

#List Comprehension
myLisss = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evenList = []
for elem in myLisss:
	if elem % 2 == 0:
		evenList.append(elem)
print(evenList)











































    

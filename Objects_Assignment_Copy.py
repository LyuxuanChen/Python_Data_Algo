#Value ID is the memory location
x = ['key']
y = ['key']
print (x==y) #This is true since the content is the same
print(id(x))
print(id(y)) #They have different locations

#Shared Reference a and b
a = ['key']
b = a
print (a is b) #Here a and b is the same item
b[0] = ['f'] #Because a and b points to the same list, changing one item changes both
print (a) #Now a becomes 'f'

#Rebinding Reference
first = ['key']
alias = first #Alias and first points to the same list object
first = ['map'] #Here first rebinds to another list [map]
print(first)
print(alias)
print(first is alias) #Now first and alias point to different objects

#Tuples
number = (0)
packed = (0,) #Must add , for single item tuple
also_packed = 0
print(type(number)) #Int
print(type(packed)) #Tuple
print(type(also_packed)) #Int

# Tuples Concatenation
values = (1,2)
previous = values
values += (3,) #Tuples immutable, so new object created here
print (previous, values)
print(values is previous)

#Tuples Immutability:
pair = ([1,2], [3,4])
# pair[0]=[9,9] This is an error argument
print(pair)


#List Augmentation
list = [1,2]
prev = list
list += [3] #Here prev and list stayes the same, operates in place
# list = list +[3] This is different, creates a new object
# += is the same as list.extend([3])
print(prev, list)
print(prev is list)

#Check Lists and Tuples Mutation:
a = [1]
b = a
x = (1,)
y = x
a+=[2]
x+=(2,)
print(b) #Should be 1,2 operated in place same object
print(y) #New version of tuple created since immutable, so just (1,)

#Packing and Unpacking Tuples:
point = (1,2,3)
x, y ,z = point #Assigns each tuple item to x,y,z
print(x,y,z) #1 2 3
#Number of items must match

#unpacking can be used to all iterable data type
#Eg: strings, lists
str = 'abc'
x, y, z = str
print(x, y, z) #abc

#Ranges:
range(3)        # Supplies 0, 1, 2
range(1, 4)     # Supplies 1, 2, 3
range(2, 8, 2)  # Supplies 2, 4, 6

#Unpacking Together:
x, y, z = (1,2,3)
a, b, c = range(3)
first,second ='Hi'
print(x,y,z)
print(a,b,c)
print(first, second)

#Unpacking Errors: Must have same size
# x, y = (1,2,3)
# print(x,y)

#Unpacking Using Astrix:
def show(x,y,z):
    print(x,y,z)
point = (1,2,3)
show(*point) # * Unpacks point to 1, 2, 3
#show(point) is error, because this funciton needs three arguments, needs unpacking



#Changing List inside tuples:
pair = ([1,2], [3,4])
pair[0][0] = 9
print(pair)
#This is fine, since only changing the list inside the tuple, not the tuple it self
#Tuple slot pair[0], pair[1] slots referr to the same object


#Append and Extend lists:
values = [1,2]
values.append([3,4])
print(values) #adds [3,4] list to the next index
values.extend([4,5]) #Unpacks
print(values)

#List Concatenation:
values = [1,2]
alias = values
values = values +[3] #Here values is created as a new object
#values+=[3] edits in place, alias stays the same
print(values, alias)

#Deleting and Removing in Lists:
values = [4,7,4,9,4]
del values[1] #Removes at index = 1
print(values)
values.remove(4) #Removes first occurence
print(values)
saved = values.pop(1) #Same as del but returns the value at that position
print(values)
print(saved)


#Sorting in Place:
values = [3,1,2]
alias = values
result = values.sort() #In palce operation, alias and values same
print(alias, values)
values = [5,3,2]
ordered = sorted(values) #New object created
print(values, ordered)


#Copying with Slices:
original = [1,2]
copied = original[:] # New object
copied[0] = 9
print(original, copied)

original = [[1,2], [3,4]]
copied = original[:]
copied[0][1] = 9 #Both original and copied's [0] refers to list here being changed, so it changes both
print(original, copied)
print(original is copied)
print(original[0] is copied[0])

#Nested Lists:
a = [1, 2]
b = [3,4]
c = [1,a,b]
d = [a,c]
a[1] = 42 #Everything else points to a list, so changing a[0] changes everything else
print(c)
print(d[0]is c[1])

#Rebinding Nested Lists:
a = [1,42]
c = [1,a,[3,4]]
d = [a,c] #[1,[1,42],[3,4]]
a = [5,6] #This creates a new object, previous reference stay the same
d[0]=1
c[1][1]= 3 #d reference to this, so now c is [1, [1,3],[3,4]]
print(a)
print(d)


#Shallow Copies Check:
a = [[1], [2]]
b = a[:] #This creates a new outer list, but the items point to the same lists
b[0].append(9) #This changes a[0] as well, as they point to the same
print(a)
b[0] = [7] #This replaces b's reference at index 0, doesn't change a
print(b)

#iteration:
values = [1,2,3,4]
blocked = [1,2]
for value in values:
    if value in blocked:
        values.remove(value)
print(values)
#after removing 1, values become [2,3,4], but iterator changes form 0 to 1
#skips 2
#better way is to iterate over a copy
values = [1,2,3,4]
blocked = [1,2]

for value in values[:]:
    if value in blocked:
        values.remove(value)
print(values)
#2 successfully removed

#Comprehension System:
squares = [number*number for number in range(5)]
print(squares)
numbers = [number for number in range (5)]
print(numbers)
#Filtering with comprehensions:
evens = [n for n in range(8) if n%2 ==0]
inverses = [1/n for n in range (-2,3) if n!= 0]
print(evens)
print(inverses)

#Comprehension to build filtered list:
values = [1,2,3,4]
blocked = [1,2]
filtered = [value for value in values if value not in blocked]
print(filtered)

#Random Module:
import random
random.seed(1)
#random.seed(1) sets the starting state of Python’s random number
# generator, making its results repeatable.
print(random.randint(1,6))
print(random.choice(('pass', 'retry')))

rolls = [random.randint(1,6) for i in range (5)]
print(rolls)


team = ["Kit", "Dirk", [1,2,3]]
backup = team.copy()
team[0] = "Kitty"
team[2].append(4)
print("team:", team)
print("backup:", backup)
print("Same list:", team is backup)

#Deep Copy:
import copy
rows = [[1, 2], [3, 4]]
backup = copy.deepcopy(rows)
rows[0].append(9)
print("rows:", rows)
print("backup:", backup)
print("Same first row:", rows[0] is backup[0])
#VS Shallow
import copy
rows = [[1, 2], [3, 4]]
backup = rows.copy()
rows[0].append(9)
print("rows:", rows)
print("backup:", backup)
print("Same first row:", rows[0] is backup[0])
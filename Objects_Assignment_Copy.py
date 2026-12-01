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


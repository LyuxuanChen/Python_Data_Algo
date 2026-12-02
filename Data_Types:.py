#Variables:
name = 'Alex' #String Type
age = 18 #Integer Type
height = 180.5 #Float Type
ismale = True #Boolean Type

print(type(height))

#Variables have Identifier (the letters), and literal (The values)

#Invalid Variable names:
# 2nd_score : cannot start with number
# first-hit: Cannot have hyphen
# class: reserved name

#Variable identifier are case sensitive
Age = 4
print(age, Age)

#Float stored in binary
print(0.1+0.2) #This is not 0.3

#significant Figures:
x = 3.14159265358979
print(f'{x:.2f}') #2 is the number of decimal places
print(round(x,2)) #round to 2 decimal

#Modulo cannot by 0
#Division and Floor Division:
print(5/2)
print(5//2)

#Checking Even or Odd:
odd = 5
even = 6
if even%2 == 0:
    print("is even")
if odd%2 == 1:
    print("is odd")

#Comparison Returns Boolean Values:
yesorno = 1 == 0 # Stores false
print(yesorno)

#Converting Data Types:
x = '1'
y = int(x)
f = float(x)
print(repr(x)) # '1'
print(repr(y)) # 1
print(repr(f)) # 1.0

#Tuples:
#One Tuple can mix types and contain tuples:
t = (3, 3.14, 'Alex', (1,2))
print( len(t))

t = 'Alex', 18, 'A+' # This automatically stores as tuple
name, age, grade = t #Unpacks
print(f'Name: {name}')

b = (1,2,3) #Joining Tuple
c = (4,5,6)
b += c
print(b)
print(b[-3:])

#List Insert
fruits = ['apple', 'orange']
fruits.insert(1, 'pineapple') #Inserts at index 1, moves others one unit right
print(fruits)
del fruits[0] #Remove at index, all other one unit left
print(fruits)

#Dictionary: Key Value Pairs:
fruit_by_code = {10: 'apple', 20: 'orange', 's': 'pear'}
print(fruit_by_code['s'])

#Set: Stores Distinct Elements Duplicates Dissapear
shapes = {'square', 'triangle', 'circle'}
print('polygon' in shapes)
print('polygon' not in shapes)
shapes.add('triangle') #Duplicate Not added
print(shapes)
shapes.add('polygon')
print(shapes)
shapes.remove('square') #removes this object, move all other left
print(shapes)

#Set Operations:
set1 = {1,2,3,5,6}
set2 = {1,3,7,8}
subset = set1<=set2 # if every element of set1 is in set2 subset
super = set1>=set2 # if every element of set2 is in set1 superset
print(set1 | set2) # Union: combines both set
print(set1 & set2) # Intersection
print(set1 - set2) # Element in set1 but not in set2
print(set1 ^ set2) # Element in exactly one set

# Enumerates gives the index and value as a tuple:
fruits = ('apple', 'orange', 'pear', 'banana')
for i, val in enumerate(fruits):
    print(i, '=', val)


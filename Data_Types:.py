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



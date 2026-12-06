def show_product(x: int,y:int) -> int: #Data type hints isn't enforced
    #Here the x,y the names are the Parameter
    #Arguments are specific values supplied, such as 3,4
    print(x*y)
def multiply(x,y):
    return x*y

result = show_product(3,4) #This Function Returns nothing, just prints inside its call
print(result)
result = multiply(3,4)
print(result)

#Returning Two Values:
def quotient_remainder(a,b):
    return (a//b, a%b)
result = quotient_remainder(17,5)
print(result) #(3,2)
quot, remain = result
print(quot, remain) # Unpacking, output: 3 2

#Record Function to find Number of Names, Max and Min Values
def summarize(record):
    values = ()
    names = ()
    for value, nm in records:
        values += (value,)
        if nm not in names:
            names+=(nm,)
    return (max(values), min(values), len(names))
records = ((2, 'Ada'), (5, 'Ben'), (4, 'Ada'))
result = summarize(records)
print(result)

def energy_kwh(watts, hours=1): # Default uses hours = 1 if no other values supplied
    return watts*hours/1000
print(energy_kwh(750))
print(energy_kwh(750, hours=2))
print(energy_kwh(hours=2, watts = 750))

# def energy_kwh(hours=1, watts): # This is not allowed, parameter without default must be first


#Map Function: map(function, iterable) iterable can be tuples, lists, set
def to_fahren(celsius):
    return celsius*9/5+32
values = [10,20,30]
mapped = map(to_fahren, values) #map is an iterator
print(next(mapped)) #Next calls map once, and iterates one unit right
print(list(mapped))

#Make taking multiple inputs and stops:
def energy_kwh(watts, hours):
    return watts*hours/1000
powers = [750, 1000, 500]
hour = [2,3]
print(list(map(energy_kwh, powers, hour))) #only two outputs

#Parameter of a function can receive other functions:
def apply_all(action, values):
    results = []
    for value in values:
        results.append(action(value))
    return results
def doub(value):
    return value*2
print(apply_all(doub, [1,2,3]))

#Lambda Syntax:
#Creates a function object
#Example
#regular:
def double(x):
    return x*2
print(list(map(double, [1,2,3])))
#Lambda:
print(list(map(
    lambda x: x*2,[1,2,3]
)))

#Example:
make_multiplier = lambda factor: (lambda value: value*factor)
#same as:
def make_multiplier(factor):
    def multiply(value):
        return value*factor
    return multiply

#integer variable not shared across
def add_bonus(amount):
    amount = amount + 1000
    print("inside:", amount)
salary = 20000
add_bonus(salary)
print("outside:", salary)

#Changing to global:
def add_bonus(amount):
    global salary
    salary = amount + 1000
    print("inside:", salary)

salary = 20000
add_bonus(salary)
print("outside:", salary)


#List shared
def add_reading(values):
    values.append(22)
    print("inside:", values)
readings = [20, 21]
add_reading(readings)
print("outside:", readings)

#The 20000 is extracted first, so not linked to the list anymore during function
def add_bonus(amount):
    amount = amount + 1000
salaries = [20000, 30000]
add_bonus(salaries[0])
print(salaries)
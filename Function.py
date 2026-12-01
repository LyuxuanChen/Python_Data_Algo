def show_product(x,y):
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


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

#Linear Search, go through all objects
#Don't need ordered:
#O(n)
def linear_search(list, target):
    for i in range (len(list)):
        if list[i] == target:
            return i
    return -1

lin = [1,3,4,6,8,10]
print(linear_search(lin, 6))

#Selecing n>3 terms using lambda
saved = list(filter(lambda x: x>4, lin))
print (saved)

#Binary Search:
#need ordered list
#O(logn)
def binary_search(list, target):
    left = 0
    right = len(list) - 1
    while (left<=right): #right is a considered element, need to compare at last
        middle = (left+right)//2
        if list[middle] == target:
            return middle
        elif list[middle] <target:
            left = middle+1
        else:
            right = middle-1
lis = [1,1,1,3,5,5,5,7,9,10,11,14,15,20]
print(binary_search(lis, 20))
#finding first occurence
def binary_search_first(list, target):
    res = -1
    left = 0
    right = len(list) - 1
    while (left<=right):
        middle = (left+right)//2
        if list[middle] == target:
            res = middle
            right = middle-1
        elif list[middle] <target:
            left = middle+1
        else:
            right = middle-1
    return res

print(binary_search_first(lis, 5))
print(binary_search(lis, 5))



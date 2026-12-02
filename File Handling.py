with open ('demo.txt', 'w') as file: #'w' is write 'r' is read
    print('Fils is open')
print('Thee block has ended') #Leaving the block closes the file

with open('demo.txt', 'w') as file:
    file.write('key\nmap\n')
with open('demo.txt', 'r') as f:
    print(repr(f.read()))
with open('demo.txt', 'r') as file :
    for line in file:
        print(repr(line)) #makes \n characters visible
        print(line)


#Saving / Reading Numbers
with open('demo_ids.txt', 'w', encoding = 'utf-8') as file:
    file.write('1001\n1002\n1003')
ids = ()
with open('demo_ids.txt', 'r', encoding = 'utf-8') as file:
    for line in file:
        ids += (int(line.strip()),)
print(ids)
print(len(ids), ids[1])

# with open('demo_ids.txt', 'w', encoding = 'utf-8') as file:
#     pass #This deletes the whole file content

with open('demo_ids.txt', 'r', encoding='utf-8') as file:
    lines = file.readlines()  # List of line strings
del lines[1]  # Delete the second line: 1002 (indexing starts at 0)
with open('demo_ids.txt', 'w', encoding='utf-8') as file:
    file.writelines(lines)
with open('demo_ids.txt', 'r', encoding='utf-8') as file:
    for l in file:
        print(l)




#Saving Simulated outcomes:
import random
random.seed()
ids = (1001, 1002, 1003)
with open('demo_results.txt', 'w', encoding = 'utf-8') as file:
    for i in ids:
        outcome = random.choice(('pass', 'retry'))
        file.write(f'{i}, {outcome}\n')
with open('demo_results.txt', 'r', encoding = 'utf-8') as file:
    print(file.read(), end='') #this end = '' removes the final \n








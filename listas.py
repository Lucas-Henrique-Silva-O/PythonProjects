from statistics import median

list_1 = [10, 20, 30, 40, 50]

print(f'Maximum value of list: {max(list_1)}')
print(f'Minimum value of list: {min(list_1)}')
print(f'Length of list: {len(list_1)}')
print(f'Sum of all elements in list: {sum(list_1)}')
print(f'Median value of list: {median(list_1)}')
print(f'Number of instances of element 10 in list: {list_1.count(10)}')
print(f'Element of index 0 in list: {list_1.index(20)}')



#Making a copy of the list

list_2 = list_1.copy()
list_2.append(60)
print(f'{list_1}')
print(f'{list_2}')

#Showing the number of instances of some elements in both lists
n = list_1.count(30)
b = list_2.count(40)
z = list_1.count(80)
print(f'NUmber of instances of 30 in list 1: {n}')
print(f'NUmber of instances of 40 in list 2: {b}')
print(f'NUmber of instances of 100 in list 1: {z}')

#Showing the index of the first instance of a element in both list

print(f'First instance of 30 in list 1: {list_1.index(30)}')
print(f'First instance of 30 in list 1: {list_2.index(60)}')

#Slicing the first list
print(f'{list_1[:]}')
print(f'{list_1[1:]}')
print(f'{list_1[2:6:2]}')
print(f'{list_1[0]}')
print(f'{list_1[3:5]}')

# Q-1

def compute_result(a, b):
    product = a * b
    if product > 1000:
        return a + b
    else:
        return product

# print(compute_result(20, 30))   # 600 → returns product
print(compute_result(50, 30))   # 1500 → returns sum = 80

# Output
# 600
# 80

# Q-2

def sum_current_previous():
    previous = 0
    for i in range(10):
        current_sum = i + previous
        print(f"Current: {i}, Previous: {previous}, Sum: {current_sum}");
        previous = i

sum_current_previous()

# Output
# Current: 0, Previous: 0, Sum: 0
# Current: 1, Previous: 0, Sum: 1
# Current: 2, Previous: 1, Sum: 3
# Current: 3, Previous: 2, Sum: 5
# Current: 4, Previous: 3, Sum: 7
# Current: 5, Previous: 4, Sum: 9
# Current: 6, Previous: 5, Sum: 11
# Current: 7, Previous: 6, Sum: 13
# Current: 8, Previous: 7, Sum: 15
# Current: 9, Previous: 8, Sum: 17

# Q-3

def even_index(s):
    return s[::2]

print(even_index("HelloWorld"))  
# Output: Hlool

# Q-4

def first_last(num):
    return num[0] == num[-1]

print(first_last([10, 20, 5, 30, 10]))
print(first_last([1032, 2, 213, 20, 540]))

# Output
# True
# False

# Q-6

def modify_list(lst):
    if len(lst) > 4:
        elem = lst.pop(4)
        lst.insert(2, elem)
        lst.append(elem)
    return lst

print(modify_list([10, 20, 30, 40, 50, 60]))
# Output: [10, 20, 50, 30, 40, 60, 50]

# Q-8

def count_elements(lst):
    count_dict = {}
    for item in lst:
        count_dict[item] = count_dict.get(item, 0) + 1
    return count_dict

print(count_elements([1, 2, 3, 2, 3, 4, 3, 2]))

# Output
# {1: 1, 2: 3, 3: 3, 4: 1}

# Q-9

colors = {'yellow', 'orange'}
new_colors = ['blue', 'black']
colors.update(new_colors)
print(colors)

# Output
# {'yellow', 'orange', 'blue', 'black'}

# Q-11

def sum_to_n(n):
    return sum(range(1, n+1))

print(sum_to_n(10))

# Output
# 55

# Q-12

def number_divisible(lst):
    for num in lst:
        if num > 150:
            break
        if num % 5 == 0:
            print(num)

number_divisible([10, 15, 30, 155, 45, 60])

# Output
# 10
# 15
# 30
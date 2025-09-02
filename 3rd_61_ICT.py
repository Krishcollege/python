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

# Q-3

def even_index(s):
    return s[::2]

print(even_index("HelloWorld"))  
# Output: Hlool

# Q-6

def modify_list(lst):
    if len(lst) > 4:
        elem = lst.pop(4)
        lst.insert(2, elem)
        lst.append(elem)
    return lst

print(modify_list([10, 20, 30, 40, 50, 60]))
# Output: [10, 20, 50, 30, 40, 60, 50]

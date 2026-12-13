


departments = {
    "IT": 5,
    "HR": 3,
    "Sales": 7,
    "Finance": 4
}

most_emp=max(departments,key=departments.get)

print(most_emp,departments[most_emp])




#SYNTAX
# # Counting
# dictionary[item] = dictionary.get(item, 0) + 1

# Maximum value
# max(dictionary, key=dictionary.get)

# Minimum value
# min(dictionary, key=dictionary.get)

# Dictionary iteration
# for key, value in dictionary.items():
#     ...

# Nested dictionary access
# students["Rahul"]["marks"]

# List slicing
# numbers[-k:] + numbers[:-k]

# Membership
# if item in collection:

# List flattening
# for sublist in nested:
#     for item in sublist:
#         ...

# Average
# sum(values) / len(values)

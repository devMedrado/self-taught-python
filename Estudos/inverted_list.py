normal_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
inverted_list = []
for i in range(len(normal_list) - 1, -1, -1):
    inverted_list.append(normal_list[i])
print(f"Original: {normal_list}")
print(f"Reversed: {inverted_list}")
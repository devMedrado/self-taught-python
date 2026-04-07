#this code power the numbers to two
numbers =  [1, 2, 3, 4, 5]
results = []
for num in numbers:
    if num > 0:
        results.append(num ** 2) 
print(f'Squared numbers: {results}')
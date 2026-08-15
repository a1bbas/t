employees = [
    {'name': 'Ali', 'salary': 50000},
    {'name': 'Ahmed', 'salary': 70000},
    {'name': 'Sara', 'salary': 40000}
]

employees2 = []

# Print all names
for i in employees:
    print(i['name'])

# Print employees with salary > 50000
for i in employees:
    if i['salary'] > 50000:
        print(i['name'], i['salary'])

# Calculate 10% bonus
for i in employees:
    tem_data = i['salary'] * (10 / 100)

    employees2.append({
        'name': i['name'],
        'salary': tem_data
    })

# Print new list
for i in employees2:
    print(i['name'], i['salary'])
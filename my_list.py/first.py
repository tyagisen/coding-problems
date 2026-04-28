fruits = ["apple", "banana", "orange"]
print(f"this is the length of fruit items: {len(fruits)}")
count = {}
for fruit_number in range(len(fruits)):
    count[fruits[fruit_number]] = fruit_number
    print(fruits[fruit_number])

print(count)
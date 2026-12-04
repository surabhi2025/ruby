marks = [45, 98, 46, 84, 99, 78]


print("Number of students marks: ", len(marks))
print("First mark: ", marks[0])
print("Last mark: ", marks[-1])
print("Fist 3 marks: ", marks[0:3])

for i in marks:
    print(i)

total = sum(marks)
print("The total: ",total)

average = total / len(marks)
print("Average Marks: ", average)


num_smallorlarge = marks[0]

for num in marks:
    if num < num_smallorlarge:
        num_smallorlarge = num
print("The smallest mark: ", num_smallorlarge)


for large in marks:
    if large > num_smallorlarge:
        num_smallorlarge = large
print("The largest Mark: ",num_smallorlarge)
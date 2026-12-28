# lists are mutable

marks = [10, 20, 30, 40, 50, 100.99]

marks[2] = 35
print(marks)

# slicing
print(marks[1:4])

# append
marks.append(60)
print(marks)

# insert
marks.insert(2, 25)
print(marks)

# sort
marks.sort()
print(marks)

# reverse
marks.reverse()
print(marks)

# loops
idx = 0
for mark in marks:
    if mark ==60:
        print(f"Found 60 at index {idx}")
        break
    idx += 1
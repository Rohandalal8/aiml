# strings are immutable
# slicing
word = "python"

print(word[2:4])

# formatting
a = 5
b = 10
sum = a + b

# normal formatting
print("The sum of {} and {} is {}".format(a, b, sum))
# indexed formatting
print("The sum of {1} and {0} is {2}".format(a, b, sum))
# named formatting
print("The sum of {x} and {y} is {z}".format(x=a, y=b, z=sum))

# F-strings
print(f"The sum of {a} and {b} is {sum}")
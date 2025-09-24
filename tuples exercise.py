#1 Tuples exercise
# an ordered and finite sequence of elements, which can be of different data types, enclosed in parentheses and separated by commas
# count how many times "apple" appears
# using .count to count how many times an item appear on the list
fruits = ("apple", "banana", "cherry", "apple", "orange")
apples_count = fruits.count("apple")
print(f"Apple appears {apples_count} times in the list.")

# finding the index of  "cherry"
# using the .index
fruits = ("apple", "banana", "cherry", "apple", "orange")
index_of_cherry = fruits.index("cherry")
print(f"The first index of cherry is: {index_of_cherry}")
# Finding "cherry" starting from a specific index
index_of_cherry_after_first = fruits.index("cherry", 2)
print(f"The index of cherry after {index_of_cherry} is: {index_of_cherry_after_first}")

# try changing one element, what happens
fruits = ("apple", "banana", "cherry", "apple", "orange","apple","apple","cherry")
apples_count = fruits.count("apple")
print(f"Apple appears {apples_count} times in the list.")

index_of_cherry = fruits.index("cherry")
print(f"The first index of cherry is: {index_of_cherry}")

index_of_cherry_after_first = fruits.index("cherry", 2)
print(f"The index of cherry after {index_of_cherry} is: {index_of_cherry_after_first}")
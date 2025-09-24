#2 dictionaries exercise
# parentheses (): group expressions and define function calls
# square brackets []: define lists and access elements
# curly braces {}: define dictionaries, sets, or enclose blocks of code like loops and conditional statements.

# base data
sources = {"A":85, "B":90, "C":78}
print("Complete dictionary:", sources)

# add a new student "D" with score 92.
sources["D"] = 92
print("Complete dictionary:", sources)

# change "A"'s score
sources["A"] = 88
print("Complete dictionary:", sources)

# remove "C" from the dictionary (use "del" or sources.pop("C"))
del sources["C"]
print("Complete dictionary:", sources)

# print all student names (keys)
print("Student names:", list(sources.keys()))

# print all scores (values)
print("Scores:", list(sources.values()))
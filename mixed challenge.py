#Student Report System
# 1. Create a list of students where each student is stored as a tuple
students_list = [
    ("Cesillia", 17, 95),
    ("Hannah", 18, 91),
    ("Ricardo", 18, 82),
    ("Meryl", 19, 73)
]

# 2. Store this list inside a dictionary called classrooom
classroom = {
    "students" : students_list}
print("Initial classroom:", classroom)

# 3. Perform the following tasks:
# Add a new student using append()
classroom["students"].append(('Rayner', 18, 97))
print("After adding Rayner:", classroom)

# Remove a student by name using remove ()
# for "item" in "collection" is to do something (loop) with item
# [0] refers to the first element of the tuple (0 - Name, 1 - Age, 3 - grade)
# != means not equal to
classroom["students"] = [student for student in classroom["students"] if student[0] != "Meryl"]
print("After removing Meryl:", classroom)

# Find the highest grade among students
# lambda is:
# - shortcut to create function without using the "def" keyword
# - Can only contain a single expression, which is evaluated and returned
# - can't contain multiple statements or complex logic.
# Main parts of lambda:
# - arguments: input parameters for lambda, similar to arguments in a regular function.
# - expression: single expression that lambda evaluates and returns.
# why use lambda in this case? to make the code concise and simple.
# f in the beginning of the parentheses allows you to embed variables and expressions directly inside strings without having to use concatenation such as "," or "+"
highest_student = max(classroom["students"], key=lambda x: x[2])
print(f"Student with highest grade is {highest_student[0]} with {highest_student[2]} score.")

# Sort the students by grade in descending order
classroom["students"].sort(key=lambda x: x[2], reverse=True)
print("Students sorted by grade (descending):")
for student in classroom["students"]:
    print(f"  {student[0]}: {student[2]}")

# Print the final classroom dictionary
print("Final classroon:", classroom)
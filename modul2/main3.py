grades = {
    ("John", "Math"): 5,
    ("Alice", "Biology"): 4,
    ("Bob", "Physics"): 3,
    ("Eve", "English"): 5,
}

john_math = grades[("John", "Math")]
print("John's grade in math is", john_math)

grades[("John2", "Math")] = 3
print(grades)

keys = grades.keys()
print(keys)

#list = list(grades.keys())
#print(list)

student, subject = keys[0]
print(student, "s grade in", subject, " is", john_math)
student = [
    ("Rucha",92),
    ("Shravani",85),
    ("Shravanee",78),
    ("Vaishnavi",72),
    ("Samruddhi",65),
    ("Smith",55),
    ("MD",48),
    ("Arsalan",38)
]

def grace_marks(s):
    name = s[0]
    marks = s[1] + 5
    return (name, marks)

grace_students = list(map(grace_marks, student))

def grading(s):
    name = s[0]
    marks = s[1]

    if marks >= 90:
        grade = 'A'
    elif marks >= 80:
        grade = 'B'
    elif marks >= 70:
        grade = 'C'
    else:
        grade = 'D'

    return (name, marks, grade)

graded_students = list(map(grading, grace_students))

print("Name   Marks   Grade")
print("---------------------")

for s in graded_students:
    print(s[0], s[1], s[2])

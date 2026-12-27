students = {
    "Ana": {"major": "Econ", "score": 90},
    "Ben": {"major": "CS", "score": 75}
}

print(students["Ben"]["major"])

for student in students:
    print(f'{student} {students[student]["score"]}')
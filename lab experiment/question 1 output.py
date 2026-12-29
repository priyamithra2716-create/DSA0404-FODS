import numpy as np

student_scores = np.array([
    [85, 90, 78, 88],
    [80, 85, 92, 75],
    [90, 95, 85, 80],
    [75, 80, 88, 90]
])

average = np.mean(student_scores, axis=0)

subjects = ["Math", "Science", "English", "History"]

print("Average scores:")
for i in range(4):
    print(subjects[i], ":", average[i])

highest = np.argmax(average)
print("Highest average subject:", subjects[highest])

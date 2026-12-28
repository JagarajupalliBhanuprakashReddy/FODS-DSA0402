
import numpy as np

# Marks of 4 students in 4 subjects
# Column order: Math, Science, English, History

student_scores = np.array([
    [85, 90, 78, 88],
    [92, 85, 80, 75],
    [78, 95, 88, 82],
    [88, 80, 92, 90]
])

# Subject names
subjects = ["Math", "Science", "English", "History"]

# Calculate average marks for each subject
average_scores = np.mean(student_scores, axis=0)

# Display average marks
print("Average Marks of Each Subject:")
for i in range(len(subjects)):
    print(subjects[i], ":", average_scores[i])

# Find the subject with the highest average
highest_index = np.argmax(average_scores)

print("\nSubject with Highest Average Score:")
print(subjects[highest_index])

print("Highest Average:", average_scores[highest_index])

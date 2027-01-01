"""Day 02: Vertical, horizontal, and grouped bar charts."""
import matplotlib.pyplot as plt
import numpy as np

# 1. Vertical bar chart
subjects = ["Math", "Python", "DBMS", "ML"]
marks = [82, 91, 78, 88]
plt.figure(figsize=(8, 5))
plt.bar(subjects, marks)
plt.title("Marks by Subject")
plt.xlabel("Subject")
plt.ylabel("Marks")
plt.ylim(0, 100)
plt.tight_layout()
plt.show()

# 2. Horizontal bar chart
courses = ["Python Programming", "Machine Learning", "Data Visualisation"]
hours = [12, 18, 9]
plt.figure(figsize=(8, 5))
plt.barh(courses, hours)
plt.title("Study Hours by Course")
plt.xlabel("Hours")
plt.ylabel("Course")
plt.tight_layout()
plt.show()

# 3. Grouped bar chart
categories = ["Week 1", "Week 2", "Week 3"]
planned = [10, 12, 14]
completed = [8, 11, 13]
x = np.arange(len(categories))
width = 0.35
plt.figure(figsize=(8, 5))
plt.bar(x - width / 2, planned, width, label="Planned")
plt.bar(x + width / 2, completed, width, label="Completed")
plt.xticks(x, categories)
plt.title("Planned vs Completed Study Hours")
plt.xlabel("Week")
plt.ylabel("Hours")
plt.legend()
plt.tight_layout()
plt.show()
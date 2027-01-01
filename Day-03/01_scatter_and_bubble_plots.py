"""Day 03: Scatter plots and bubble charts."""
import matplotlib.pyplot as plt

# 1. Scatter plot: relationship between two numeric variables
study_hours = [1, 2, 3, 4, 5, 6, 7, 8]
test_scores = [48, 52, 61, 65, 70, 78, 83, 89]
plt.figure(figsize=(8, 5))
plt.scatter(study_hours, test_scores)
plt.title("Study Hours vs Test Scores")
plt.xlabel("Study Hours")
plt.ylabel("Test Score")
plt.grid(True)
plt.tight_layout()
plt.show()

# 2. Bubble chart: marker size represents a third numeric variable
experience = [1, 2, 3, 4, 5, 6]
salary = [3.0, 3.8, 4.5, 5.4, 6.2, 7.5]  # illustrative values
project_count = [1, 2, 3, 4, 5, 7]
bubble_sizes = [count * 80 for count in project_count]
plt.figure(figsize=(8, 5))
plt.scatter(experience, salary, s=bubble_sizes, alpha=0.6)
plt.title("Experience, Salary, and Project Count")
plt.xlabel("Years of Experience")
plt.ylabel("Salary (illustrative units)")
plt.grid(True)
plt.tight_layout()
plt.show()
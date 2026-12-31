import matplotlib.pyplot as plt

# Example 1: A simple line plot
months = ["Jan", "Feb", "Mar", "Apr", "May"]
study_hours = [10, 14, 12, 18, 22]

plt.figure(figsize=(8, 5))
plt.plot(months, study_hours, marker="o", label="Study hours")
plt.title("Monthly Study Hours")
plt.xlabel("Month")
plt.ylabel("Hours")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

# Example 2: Compare two lines
python_hours = [8, 10, 12, 15, 18]
math_hours = [12, 11, 14, 13, 16]

plt.figure(figsize=(8, 5))
plt.plot(months, python_hours, marker="o", label="Python")
plt.plot(months, math_hours, marker="s", label="Mathematics")
plt.title("Monthly Learning Time")
plt.xlabel("Month")
plt.ylabel("Hours")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

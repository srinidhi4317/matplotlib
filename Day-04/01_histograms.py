"""Day 4: Histograms and bin selection."""
import matplotlib.pyplot as plt

exam_scores = [42, 48, 51, 55, 57, 59, 60, 61, 63, 64, 65, 67,
               68, 70, 72, 73, 74, 76, 78, 81, 84, 88, 92]

fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(exam_scores, bins=8, edgecolor="black")
ax.set_title("Distribution of Exam Scores")
ax.set_xlabel("Score")
ax.set_ylabel("Number of students")
ax.grid(axis="y", alpha=0.25)
plt.tight_layout()
plt.show()

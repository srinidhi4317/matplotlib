"""Day 5: Pie and donut charts."""
import matplotlib.pyplot as plt

labels = ["Python", "JavaScript", "Java", "C++"]
values = [40, 30, 20, 10]

fig, ax = plt.subplots(figsize=(7, 6))
ax.pie(values, labels=labels, autopct="%1.1f%%", startangle=90,
       wedgeprops={"edgecolor": "white"})
ax.set_title("Programming Language Preferences")
ax.axis("equal")
plt.tight_layout()
plt.show()

# Donut variant: draw a white circle over the centre.
fig, ax = plt.subplots(figsize=(7, 6))
ax.pie(values, labels=labels, autopct="%1.1f%%", startangle=90,
       wedgeprops={"width": 0.42, "edgecolor": "white"})
ax.set_title("Donut Chart — Programming Language Preferences")
ax.axis("equal")
plt.tight_layout()
plt.show()

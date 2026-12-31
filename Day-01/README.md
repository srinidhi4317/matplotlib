# Day 01 — Matplotlib introduction and line plots

## 1. What is Matplotlib?

Matplotlib is a Python library used to create visualizations such as line graphs, bar charts, scatter plots, histograms, and many other plots.

It is useful in data analysis and machine learning because a graph can reveal patterns, trends, relationships, and unusual observations that may be difficult to notice in a table.

## 2. Important vocabulary

- **Figure:** The complete drawing area or window that contains the visualization.
- **Axes:** The actual plotting area where data is drawn. One figure can contain multiple axes.
- **Axis:** The x-axis or y-axis, which provides the coordinate scale.
- **Title:** Describes what the graph represents.
- **Label:** Explains what each axis measures.
- **Legend:** Identifies plotted data series.

## 3. Basic line plot

A line plot displays values as points and connects them with lines. It is commonly used to show change over an ordered variable, especially time.

Example: monthly study hours.

```python
import matplotlib.pyplot as plt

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
```

### Explanation

- `import matplotlib.pyplot as plt`: imports Matplotlib's plotting interface.
- `months`: x-axis categories.
- `study_hours`: y-axis values. Each value corresponds to the month at the same index.
- `plt.figure(figsize=(8, 5))`: creates a figure that is 8 inches wide and 5 inches tall.
- `plt.plot(...)`: draws the line graph.
- `marker="o"`: shows a circular marker at each data point.
- `label="Study hours"`: names the series for the legend.
- `plt.title()`: adds a title.
- `plt.xlabel()` and `plt.ylabel()`: describe the axes.
- `plt.grid(True)`: adds grid lines to make values easier to read.
- `plt.legend()`: displays the series label.
- `plt.tight_layout()`: adjusts spacing to reduce overlap.
- `plt.show()`: displays the graph.

## 4. Multiple lines on one graph

Use multiple calls to `plt.plot()` when you want to compare trends.

```python
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May"]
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
```

The legend helps distinguish the two series. The marker shapes also make the lines easier to tell apart.

## 5. When should you use a line plot?

Use a line plot when:
- The x-axis has a meaningful order, such as dates, months, or iterations.
- You want to understand an upward or downward trend.
- You want to compare how multiple quantities change over the same ordered range.

Avoid connecting unrelated categories with a line when there is no meaningful order.

## 6. Common mistakes

1. The x and y lists have different lengths.
2. Values are in the wrong order.
3. Axis labels or units are missing.
4. Too many lines make the graph difficult to read.
5. A line is used for categories that have no meaningful sequence.

## 7. Practice

1. Create a line graph of your study hours for seven days.
2. Add a second line for exercise time.
3. Change the marker from `"o"` to `"s"` and observe the difference.
4. Remove `plt.grid(True)`. What becomes harder to read?
5. Make the figure wider by changing `figsize`.

## 8. Key takeaway

A line plot is mainly used to understand trends and changes across an ordered x-axis. Learn the relationship between figure, axes, x-axis, y-axis, labels, title, legend, and plotted data before moving to other chart types.

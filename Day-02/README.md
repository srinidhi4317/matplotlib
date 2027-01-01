# Day 2 — Bar Charts

A bar chart compares values across discrete categories. Bar height or length represents the value.

## Vertical bar chart

    plt.bar(categories, values)

Use it when category labels are short and you want to compare quantities.

## Horizontal bar chart

    plt.barh(categories, values)

Use it when labels are long or there are many categories.

## Grouped bar chart

Place multiple bars beside each other for every category. This helps compare groups such as planned versus completed hours.

    x = np.arange(len(categories))
    width = 0.35
    plt.bar(x - width / 2, first_values, width, label="Group A")
    plt.bar(x + width / 2, second_values, width, label="Group B")
    plt.xticks(x, categories)
    plt.legend()

## Important functions
- figure(figsize=(8, 5)) controls figure size.
- bar() and barh() create vertical and horizontal bars.
- title(), xlabel(), and ylabel() add context.
- xticks() sets category labels at chosen positions.
- legend() identifies plotted groups.
- tight_layout() reduces clipping.

Use bar charts for category comparisons. Use a histogram to inspect the distribution of continuous numeric values.

## Practice
1. Create a vertical bar chart of marks in five subjects.
2. Make a horizontal chart of time spent on activities.
3. Compare two students using grouped bars.
4. Change the figure size and axis labels.
5. Explain why a histogram and bar chart are not interchangeable.

Run: python Day-02/01_bar_charts.py
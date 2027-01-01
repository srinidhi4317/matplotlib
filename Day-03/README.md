# Day 3 — Scatter Plots and Bubble Charts

## Scatter plot
A scatter plot displays the relationship between two numerical variables. Each point represents one observation.

    plt.scatter(x_values, y_values)

Use it to explore positive or negative associations, clusters, and unusual observations. A visible association does not prove that one variable causes the other.

## Bubble chart
A bubble chart is a scatter plot where marker size represents a third numerical variable.

    plt.scatter(x, y, s=bubble_sizes, alpha=0.6)

- x: first numerical variable.
- y: second numerical variable.
- s: marker size.
- alpha: transparency from 0 to 1.

Scale marker sizes thoughtfully so the visual differences remain readable.

## Why this matters for ML
Scatter plots help explore relationships between features, possible outliers, clusters, and patterns before modelling.

## Practice
1. Plot study hours against test scores.
2. Change the data to create a negative relationship.
3. Add a third variable using bubble sizes.
4. Identify any unusual points.
5. Explain why correlation does not establish causation.

Run: python Day-03/01_scatter_and_bubble_plots.py
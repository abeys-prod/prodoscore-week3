import matplotlib.pyplot as plt
import numpy as np
from week3_question3 import get_stats

# pull the already-computed stats — no re-doing the math
stats = get_stats()

# ── Correlation: avg_score vs CV ──────────────────────────────────────────────

correlation = stats['avg_score'].corr(stats['cv'])
print(f'Pearson correlation (avg_score vs CV): {correlation:.3f}')

# ── Scatter plot ──────────────────────────────────────────────────────────────

fig, ax = plt.subplots(figsize=(9, 6))

ax.scatter(stats['avg_score'], stats['cv'], color='steelblue', s=80, zorder=3)

# label each dot with the employee's name
for _, row in stats.iterrows():
    ax.annotate(row['fullname'], (row['avg_score'], row['cv']),
                textcoords='offset points', xytext=(6, 3), fontsize=8)

# trend line
m, b = np.polyfit(stats['avg_score'], stats['cv'], 1)
x_range = np.linspace(stats['avg_score'].min(), stats['avg_score'].max(), 100)
ax.plot(x_range, m * x_range + b, color='tomato', linewidth=1.5,
        linestyle='--', label=f'Trend  (r = {correlation:.2f})')

ax.set_xlabel('Average Score (productivity)')
ax.set_ylabel('Coefficient of Variation (volatility)')
ax.set_title('Consistency vs Productivity — May 2026')
ax.legend()
ax.grid(alpha=0.3)
plt.tight_layout()
plt.show()


# Employees who score higher tend to also be more consistent. 
# The top performers in this org aren't just productive, they're reliably 
# productive day to day.

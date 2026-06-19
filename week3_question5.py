import pandas as pd
import matplotlib.pyplot as plt
from week3_question3 import get_stats

scores_raw = pd.read_csv('prodoscore_employee_prodoscore.csv')

# ── Apply same filters ────────────────────────────────────────────────────────

df = scores_raw[scores_raw['domain_id'] == 9].copy()
df['date'] = pd.to_datetime(df['date'])
df = df[df['date'].dt.dayofweek < 5]
df = df[df['score'] > 0]

# limit to employees who cleared the 15-day threshold
eligible_ids = get_stats()['employee_id']
df = df[df['employee_id'].isin(eligible_ids)]

# ── Average score by weekday ──────────────────────────────────────────────────

df['weekday'] = df['date'].dt.day_name()

DAY_ORDER = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']

rhythm = (
    df.groupby('weekday')['score']
    .mean()
    .reindex(DAY_ORDER)
    .round(2)
    .reset_index()
)
rhythm.columns = ['weekday', 'avg_score']

print('Average score by weekday:')
print(rhythm.to_string(index=False))

best_day  = rhythm.loc[rhythm['avg_score'].idxmax(), 'weekday']
worst_day = rhythm.loc[rhythm['avg_score'].idxmin(), 'weekday']
print(f'\nStrongest day: {best_day}  ({rhythm["avg_score"].max():.2f})')
print(f'Weakest day:   {worst_day}  ({rhythm["avg_score"].min():.2f})')

# ── Bar chart ─────────────────────────────────────────────────────────────────

colors = [
    'steelblue' if d == best_day else
    'tomato'    if d == worst_day else
    'lightsteelblue'
    for d in rhythm['weekday']
]

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(rhythm['weekday'], rhythm['avg_score'], color=colors, edgecolor='white')

# value labels on each bar
for bar, val in zip(bars, rhythm['avg_score']):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3,
            f'{val:.1f}', ha='center', va='bottom', fontsize=10)

ax.set_xlabel('Day of Week')
ax.set_ylabel('Average Score')
ax.set_title("Company's Weekly Rhythm — May 2026")
ax.set_ylim(rhythm['avg_score'].min() - 5, rhythm['avg_score'].max() + 5)
plt.tight_layout()
plt.show()

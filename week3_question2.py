import pandas as pd
import matplotlib.pyplot as plt

scores_raw = pd.read_csv('prodoscore_employee_prodoscore.csv')

# filter to domain 9, weekdays, score > 0
df = scores_raw[scores_raw['domain_id'] == 9].copy()
df['date'] = pd.to_datetime(df['date'])
df = df[df['date'].dt.dayofweek < 5]
df = df[df['score'] > 0]

# isolate Mike Perrone
mike = df[df['employee_id'] == 980].sort_values('date').reset_index(drop=True)

# 5-day rolling average (min_periods=1 so early dates still plot)
mike['rolling_avg'] = mike['score'].rolling(window=5, min_periods=1).mean()

print(mike[['date', 'score', 'rolling_avg']].to_string(index=False))

# ── Plot ──────────────────────────────────────────────────────────────────────

fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(mike['date'], mike['score'], marker='o', linewidth=1.5,
        color='steelblue', label='Daily score')
ax.plot(mike['date'], mike['rolling_avg'], linewidth=2.5,
        color='tomato', linestyle='--', label='5-day rolling avg')

ax.set_title('Mike Perrone — Daily Prodoscore, May 2026')
ax.set_xlabel('Date')
ax.set_ylabel('Score')
ax.legend()
ax.grid(axis='y', alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# steady throughout, with a weak final week pulling the average down.


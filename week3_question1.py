import pandas as pd
import matplotlib.pyplot as plt

scores_raw = pd.read_csv('prodoscore_employee_prodoscore.csv')
employees  = pd.read_csv('prodoscore_employees.csv')

print('scores shape:', scores_raw.shape)
print('employees shape:', employees.shape)

# ── Step 1: Set the table ─────────────────────────────────────────────────────

df = scores_raw[scores_raw['domain_id'] == 9].copy()
df['date'] = pd.to_datetime(df['date'])

# weekdays only (Monday=0 … Friday=4)
df = df[df['date'].dt.dayofweek < 5]

# real working days: score > 0
df = df[df['score'] > 0]

print(f'\nRows after filtering: {len(df):,}')
print(f'Unique employees:     {df["employee_id"].nunique()}')
print(f'Date range:           {df["date"].min().date()} → {df["date"].max().date()}')

# ── Active days per employee ──────────────────────────────────────────────────

day_counts = (
    df.groupby('employee_id')['date']
    .nunique()
    .rename('active_days')
    .reset_index()
)

day_counts = day_counts.merge(
    employees[['id', 'domain_id', 'fullname', 'department_name']],
    left_on='employee_id', right_on='id',
    how='left'
).drop(columns='id')

day_counts = day_counts.sort_values('active_days', ascending=False).reset_index(drop=True)

print('\nActive days per employee:')
print(day_counts[['fullname', 'department_name', 'active_days']].to_string())

print('\nDistribution summary:')
print(day_counts['active_days'].describe().round(1))
print()
print(day_counts['active_days'].value_counts().sort_index())

# ── Histogram ─────────────────────────────────────────────────────────────────

fig, ax = plt.subplots(figsize=(8, 4))
ax.hist(day_counts['active_days'], bins=range(1, day_counts['active_days'].max() + 2),
        edgecolor='white', color='steelblue')
ax.set_xlabel('Active working days in May')
ax.set_ylabel('Number of employees')
ax.set_title('How many real working days does each employee have this month?')
plt.tight_layout()
plt.show()

# ── Minimum day threshold ─────────────────────────────────────────────────────
# May 2026 has 21 weekdays.
# gives a full work-week of signal before calling someone consistent or volatile.

MIN_DAYS = 15 
# this is because it goes 15 11 then a bunch of 2s 

eligible = day_counts[day_counts['active_days'] >= MIN_DAYS]
excluded = day_counts[day_counts['active_days'] <  MIN_DAYS]

print(f'\nThreshold : {MIN_DAYS} active days')
print(f'Eligible  : {len(eligible)} employees')
print(f'Excluded  : {len(excluded)} employees (too few days to judge)')

if len(excluded):
    print('\nExcluded employees:')
    print(excluded[['fullname', 'active_days']].to_string(index=False))

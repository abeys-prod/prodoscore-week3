import pandas as pd
import matplotlib.pyplot as plt

MIN_DAYS = 15


def get_stats():
    """Load, filter, and return per-employee avg_score, std_dev, cv, and name."""
    scores_raw = pd.read_csv('prodoscore_employee_prodoscore.csv')
    employees  = pd.read_csv('prodoscore_employees.csv')

    df = scores_raw[scores_raw['domain_id'] == 9].copy()
    df['date'] = pd.to_datetime(df['date'])
    df = df[df['date'].dt.dayofweek < 5]
    df = df[df['score'] > 0]

    day_counts = df.groupby('employee_id')['date'].nunique().rename('active_days')
    eligible_ids = day_counts[day_counts >= MIN_DAYS].index
    df = df[df['employee_id'].isin(eligible_ids)]

    stats = df.groupby('employee_id')['score'].agg(
        avg_score='mean',
        std_dev='std'
    ).reset_index()

    stats['cv'] = stats['std_dev'] / stats['avg_score']

    stats = stats.merge(
        employees[['id', 'fullname', 'department_name']],
        left_on='employee_id', right_on='id',
        how='left'
    ).drop(columns='id')

    stats = stats.sort_values('cv').reset_index(drop=True)
    stats['consistency_rank'] = stats.index + 1

    return stats


# ───────────
if __name__ == '__main__':
    stats = get_stats()

    print('Full consistency ranking (rank 1 = steadiest):')
    print(stats[['consistency_rank', 'fullname', 'department_name',
                 'avg_score', 'std_dev', 'cv']].round(3).to_string(index=False))

    print(f'\nSteadiest:     {stats.iloc[0]["fullname"]}  (CV = {stats.iloc[0]["cv"]:.3f})')
    print(f'Most volatile: {stats.iloc[-1]["fullname"]}  (CV = {stats.iloc[-1]["cv"]:.3f})')

    fig, ax = plt.subplots(figsize=(10, 6))
    colors = ['tomato' if i == len(stats) - 1 else
              'steelblue' if i == 0 else
              'lightsteelblue' for i in range(len(stats))]

    ax.barh(stats['fullname'], stats['cv'], color=colors)
    ax.set_xlabel('Coefficient of Variation (lower = more consistent)')
    ax.set_title('Employee Consistency Ranking — May 2026')
    ax.invert_yaxis()
    plt.tight_layout()
    plt.show()

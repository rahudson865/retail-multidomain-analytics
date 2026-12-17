from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def load(root, name, columns, numeric, date=None):
    d = pd.read_csv(Path(root)/f'{name}.csv')
    if set(d.columns) != set(columns) or d.empty or d.isna().any().any():
        raise ValueError(f'Invalid schema or missing values: {name}')
    for c in numeric:
        d[c] = pd.to_numeric(d[c], errors='raise')
        if not np.isfinite(d[c]).all(): raise ValueError(c)
    if date:
        d[date] = pd.to_datetime(d[date], errors='raise')
        if d[date].duplicated().any(): raise ValueError('Duplicate dates')
        d = d.sort_values(date)
    return d

def save(ax, out, name, title, ylabel=''):
    ax.set_title(title, loc='left', fontweight='bold'); ax.set_ylabel(ylabel)
    ax.spines[['top','right']].set_visible(False)
    ax.figure.tight_layout(); ax.figure.savefig(out/f'{name}.png', dpi=150); plt.close(ax.figure)

def axes(): return plt.subplots(figsize=(8,4.5))[1]

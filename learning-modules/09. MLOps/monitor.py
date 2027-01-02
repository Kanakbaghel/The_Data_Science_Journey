"""Data drift check with the Population Stability Index (PSI)."""
import numpy as np


def psi(expected, actual, bins=10):
    edges = np.unique(np.quantile(expected, np.linspace(0, 1, bins + 1)))
    edges[0], edges[-1] = -np.inf, np.inf
    e = np.histogram(expected, edges)[0] / len(expected)
    a = np.histogram(actual, edges)[0] / len(actual)
    e, a = np.clip(e, 1e-4, None), np.clip(a, 1e-4, None)
    return float(np.sum((a - e) * np.log(a / e)))


if __name__ == '__main__':
    import pandas as pd
    from pathlib import Path
    age = pd.read_csv(Path(__file__).parent / 'data' / 'titanic.csv')['Age'].dropna()
    print('same data      :', round(psi(age, age), 3))
    print('ages + 15 years:', round(psi(age, age + 15), 3), '(above 0.25 is usually treated as a big shift)')

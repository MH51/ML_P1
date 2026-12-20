#%%
import matplotlib.pyplot as plt
import numpy as np


def get_data():
    base_cond = np.array([
        [18, 20, 19, 18, 13, 4, 1],
        [20, 17, 12, 9, 3, 0, 0],
        [20, 20, 20, 12, 5, 3, 0],
    ])
    cond1 = np.array([
        [18, 19, 18, 19, 20, 15, 14],
        [19, 20, 18, 16, 20, 15, 9],
        [19, 20, 20, 20, 17, 10, 0],
        [20, 20, 20, 20, 7, 9, 1],
    ])
    cond2 = np.array([
        [20, 20, 20, 20, 19, 17, 4],
        [20, 20, 20, 20, 20, 19, 7],
        [19, 20, 20, 19, 19, 15, 2],
    ])
    cond3 = np.array([
        [20, 20, 20, 20, 19, 17, 12],
        [18, 20, 19, 18, 13, 4, 1],
        [20, 19, 18, 17, 13, 2, 0],
        [19, 18, 20, 20, 15, 6, 0],
    ])
    return [base_cond, cond1, cond2, cond3]


results = get_data()
xdata = np.arange(7)  # Iterations 0..6; use np.arange(7) / 5. if you want normalized ticks

styles = [
    ("Base", "r", "-"),
    ("Cond 1", "g", "--"),
    ("Cond 2", "b", ":"),
    ("Cond 3", "k", "-."),
]

fig, ax = plt.subplots()

for data, (label, color, linestyle) in zip(results, styles):
    mean = data.mean(axis=0)
    low = data.min(axis=0)
    high = data.max(axis=0)

    ax.plot(xdata, mean, color=color, linestyle=linestyle, label=label)
    ax.fill_between(xdata, low, high, color=color, alpha=0.15)

ax.set_ylabel("Success Rate", fontsize=16)
ax.set_xlabel("Iteration Number", fontsize=16, labelpad=6)
ax.set_title("Robot Performance", fontsize=20)
ax.legend(loc="lower left")

plt.tight_layout()
plt.show()

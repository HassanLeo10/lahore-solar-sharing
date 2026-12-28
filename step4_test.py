# STEP 4: Do the results survive if my assumptions are wrong?

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from step1_solar import solar_per_kw
from step2_homes import HOMES, hourly_use
from step3_sharing import PANELS_KW, compare

ME = "My family (rents)"


def results(solar, use, panels):
    made, own, spare, shared = compare(solar, use, panels)
    total = made.sum().sum()
    return (100 * own.sum().sum() / total,
            100 * (own.sum().sum() + shared.sum().sum()) / total,
            100 * shared[ME].sum() / use[ME].sum())


if __name__ == "__main__":
    data = solar_per_kw()
    use = hourly_use(data["time"])

    # Test 1: smaller and larger solar systems
    sizes = [2, 3, 4, 5, 6, 8, 10]
    rows = [results(data["solar"], use, {h: kw for h in PANELS_KW}) for kw in sizes]
    table = pd.DataFrame(rows, index=sizes, columns=["used alone %", "used shared %", "my family from solar %"])
    print("kW per owner:\n" + table.round(0).to_string())

    # Test 2: 200 random streets. The four invented homes get random sizes and random AC hours.
    rng = np.random.default_rng(1)
    rows = []
    for _ in range(200):
        homes = {}
        for name, (size, ac, busy) in HOMES.items():
            if name != ME:
                start, length = rng.integers(0, 24), rng.integers(6, 15)
                size, ac = rng.uniform(0.5, 1.5), [(start + k) % 24 for k in range(length)]
            homes[name] = (size, ac, busy)
        rows.append(results(data["solar"], hourly_use(data["time"], homes), PANELS_KW))
    rows = pd.DataFrame(rows, columns=table.columns)
    print("\n200 random streets (low = 5th, high = 95th percentile):")
    print(rows.quantile([0.05, 0.5, 0.95]).set_axis(["low", "middle", "high"]).round(0).to_string())

    table.iloc[:, :2].plot(marker="o", figsize=(8, 4.5))
    plt.title("How much of the solar power the street can use")
    plt.xlabel("Solar per owner (kW)"); plt.ylabel("Solar used in the street (%)")
    plt.ylim(0, 105); plt.tight_layout()
    plt.savefig("4_test.png", dpi=150)
    print("Saved 4_test.png")

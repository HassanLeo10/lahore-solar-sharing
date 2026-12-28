# STEP 3: What changes if the homes share their solar power?

import pandas as pd
import matplotlib.pyplot as plt
from step1_solar import solar_per_kw
from step2_homes import hourly_use

# ASSUMPTION: three homes own their roof and have 5 kW each. My family and the shop rent, so they have none.
PANELS_KW = {"Office couple": 5, "Retired parents": 5, "Large family": 5}


def compare(solar, use, panels=PANELS_KW):
    """Return hourly tables: solar used by its owner, spare solar, and spare solar taken by each neighbour."""
    made = pd.DataFrame({home: solar * panels.get(home, 0) for home in use})
    own = made.where(made < use, use)               # each hour a home can use its own solar, up to its need
    spare = (made - own).sum(axis=1)                # what the owners cannot use
    need = use - own                                # what each home still needs
    total_need = need.sum(axis=1)
    part = (spare / total_need.where(total_need > 0)).clip(upper=1).fillna(0)
    shared = need.mul(part, axis=0)                 # split the spare solar in proportion to need
    return made, own, spare, shared


if __name__ == "__main__":
    data = solar_per_kw()
    use = hourly_use(data["time"])
    made, own, spare, shared = compare(data["solar"], use)

    total = made.sum().sum()
    alone, together = own.sum().sum(), own.sum().sum() + shared.sum().sum()
    print(f"Solar made in a year:   {total:.0f} kWh")
    print(f"Used without sharing:   {alone:.0f} kWh ({100 * alone / total:.0f}%)")
    print(f"Used with sharing:      {together:.0f} kWh ({100 * together / total:.0f}%)")

    before, after = 100 * own.sum() / use.sum(), 100 * (own + shared).sum() / use.sum()
    table = pd.DataFrame({"Without sharing": before, "With sharing": after})
    print("\nPart of each home's electricity that comes from solar (%):")
    print(table.round(0).to_string())

    # Money, from my family's side
    bill = pd.read_csv("lahore_home_electricity.csv")
    grid_price = bill["bill_rs"].sum() / bill["units_kwh"].sum()    # what we really paid per unit
    BUYBACK = 11         # Rs per unit the grid pays new solar owners (reports in 2026 range from 8 to 13)
    fair_price = (grid_price + BUYBACK) / 2                         # ASSUMPTION: meet in the middle
    units = shared["My family (rents)"].sum()
    print(f"\nMy family pays the grid Rs {grid_price:.0f} a unit; the grid pays solar owners about Rs {BUYBACK}.")
    print(f"At a shared price of Rs {fair_price:.0f}, {units:.0f} units would save us Rs {units * (grid_price - fair_price):.0f} a year,")
    print(f"and the neighbours would earn Rs {units * (fair_price - BUYBACK):.0f} more than by selling to the grid.")

    table.plot.bar(figsize=(9, 4.8), rot=15)
    plt.title("How much of each home's electricity comes from solar")
    plt.ylabel("Part of yearly use (%)")
    plt.tight_layout()
    plt.savefig("3_sharing.png", dpi=150)
    print("Saved 3_sharing.png")

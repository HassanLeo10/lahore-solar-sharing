# STEP 2: When do five neighbouring homes use electricity?
# Home 1 is my family, with our real monthly units. The other four are invented examples.

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

NORMAL = 161      # units in a month without AC or heater (from my lahore-home-electricity project)

# ASSUMPTIONS: hours when each home runs its AC or heater, and its size compared with my family's
#        name                    size  AC hours                           busy hours (lights, cooking, TV)
HOMES = {
    "My family (rents)":        (1.0, [13, 14, 15, 16, *range(22, 24), *range(0, 6)], range(7, 23)),
    "Office couple":            (0.7, [*range(19, 24), *range(0, 6)],                 [6, 7, *range(18, 23)]),
    "Retired parents":          (0.8, [*range(12, 18), *range(22, 24), *range(0, 4)], range(6, 22)),
    "Large family":             (1.3, [*range(13, 18), *range(21, 24), *range(0, 7)], range(6, 24)),
    "Small shop (rents)":       (1.0, range(11, 22),                                  range(10, 22)),
}


def monthly_units():
    """My family's units for each calendar month (1 to 12). June appears twice, so it is averaged."""
    bill = pd.read_csv("lahore_home_electricity.csv")
    return bill.groupby(bill["month"].str[5:].astype(int))["units_kwh"].mean()


def hourly_use(time, homes=HOMES):
    """Spread each home's monthly units over the hours of the month."""
    units, month, hour = monthly_units(), time.dt.month, time.dt.hour
    use = pd.DataFrame(index=time.index)
    for name, (size, ac_hours, busy_hours) in homes.items():
        busy = np.where(hour.isin(list(busy_hours)), 3.0, 1.0)     # busy hours use 3 times more
        ac = np.where(hour.isin(list(ac_hours)), 1.0, 0.0)
        normal = month.map(units.clip(upper=NORMAL))
        extra = month.map((units - NORMAL).clip(lower=0))
        use[name] = size * (normal * busy / pd.Series(busy).groupby(month.values).transform("sum").values
                            + extra * ac / pd.Series(ac).groupby(month.values).transform("sum").values)
    return use


if __name__ == "__main__":
    time = pd.read_csv("lahore_weather_2025.csv", parse_dates=["time"])["time"]
    use = hourly_use(time)
    print("Units used in a year:")
    print(use.sum().round(0).to_string())
    print("Check, my family's bills add up to:", monthly_units().sum())

    july = time.dt.month == 7
    use[july].groupby(time[july].dt.hour).mean().plot(figsize=(9, 4.5))
    plt.title("Average July day in the five homes")
    plt.legend(loc="upper left", bbox_to_anchor=(1, 1))
    plt.xlabel("Hour of the day"); plt.ylabel("kWh in that hour")
    plt.tight_layout()
    plt.savefig("2_homes.png", dpi=150)
    print("Saved 2_homes.png")

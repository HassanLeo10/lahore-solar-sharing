# STEP 1: How much electricity does 1 kW of rooftop solar make in Lahore, hour by hour?

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from panel import best_point        # the panel model from my solar-panel-control project

NOCT = 47            # panel temperature on a standard sunny day (C)
SYSTEM_LOSS = 0.14   # ASSUMPTION: dust, wiring and inverter losses together


def solar_per_kw():
    """Return a table with one row per hour of 2025 and the output of 1 kW of panels (kWh)."""
    data = pd.read_csv("lahore_weather_2025.csv", parse_dates=["time"])
    cell_temp = data["air_temp"] + data["sun"] * (NOCT - 20) / 800
    watts = [best_point(s, t)[1] if s > 10 else 0 for s, t in zip(data["sun"], cell_temp)]
    data["solar"] = np.array(watts) * 5 / 1000 * (1 - SYSTEM_LOSS)    # 5 panels of 200 W = 1 kW
    return data


if __name__ == "__main__":
    data = solar_per_kw()
    print(f"1 kW of panels makes {data['solar'].sum():.0f} kWh a year")

    day = data.groupby([data["time"].dt.month, data["time"].dt.hour])["solar"].mean()
    for month, name in [(6, "June"), (12, "December")]:
        print(f"Average {name} day: {day[month].sum():.1f} kWh")
        plt.plot(day[month], label=name)
    plt.title("Average output of 1 kW of rooftop solar in Lahore")
    plt.xlabel("Hour of the day"); plt.ylabel("kWh in that hour")
    plt.legend(); plt.tight_layout()
    plt.savefig("1_solar.png", dpi=150)
    print("Saved 1_solar.png")

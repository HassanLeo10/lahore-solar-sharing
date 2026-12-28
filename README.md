# Could a renting family in Lahore use a neighbour's solar power?

A simulation of five neighbouring homes that share rooftop solar, using 13 months of my own family's electricity use and real 2025 Lahore weather.

## Why I did this

My family rents a home in Lahore. In my [electricity project](https://github.com/HassanLeo10/lahore-home-electricity) I found that our summer bills are high, but as tenants we cannot easily install solar panels. In Europe, energy communities let neighbours share solar power. I wanted to know what that could mean for a family like mine.

There is also a new reason. In February 2026 Pakistan replaced net metering with net billing. New solar owners now get only about Rs 8 to 13 for each extra unit they send to the grid, while my family paid about Rs 55 for each unit we bought.

## What I found

In my example street, three homes own their roof and have 5 kW of solar each. My family and a small shop rent and have none.

**1. Sharing nearly doubles the solar power used in the street,** from 27% to 49% of what the panels make.

**2. My family could get about 31% of its electricity from solar without owning a panel.** The shop could get about 45%, because it is busy in the daytime.

![Solar share by home](3_sharing.png)

**3. Both sides could gain.** At a price halfway between what we pay (Rs 55) and what the grid pays (about Rs 11), my family would save about Rs 36,000 a year, and the owners together would earn the same amount more.

**4. The result holds when I change my assumptions.** In 200 random streets, the solar used went from 17-48% without sharing to 38-66% with sharing. My family got 21-39% of its electricity from solar.

![Size test](4_test.png)

## What I am not sure about

- **Only my family's monthly units are real.** The other four homes are invented examples.
- **Our bill shows months, not hours.** I assumed when each home uses its AC. A smart meter would settle this.
- **Every day in a month has the same pattern,** so real homes would be less regular and could use less of the solar power.
- **The panels lie flat in the model,** and I assumed 14% of the power is lost to dust, wiring and the inverter.
- **Weather and use are from different years.** The weather is 2025, but our January to May use is from 2026.
- **The money ignores real costs,** such as meters, wiring and grid fees.
- **I did not check whether Pakistan's rules allow neighbours to share power like this.** It is a simulation, not a plan.

## How to run it

```
python -m pip install numpy pandas matplotlib
python step1_solar.py
python step2_homes.py
python step3_sharing.py
python step4_test.py
```

| File | What it does |
|---|---|
| `step1_solar.py` | Works out what 1 kW of solar makes in each hour of 2025 |
| `step2_homes.py` | Spreads each home's monthly units over the hours of the day |
| `step3_sharing.py` | Compares the street with and without sharing |
| `step4_test.py` | Changes the assumptions to see if the result holds |
| `panel.py` | The solar panel model from my [solar panel control project](https://github.com/HassanLeo10/solar-panel-control) |

## Sources

- Electricity: our own bill, with names and account numbers removed
- Weather: [Open-Meteo](https://open-meteo.com/) historical data for Lahore
- Solar panel model: Villalva et al. (2009), Kyocera KC200GT panel
- Grid price for solar owners: [Profit, 10 February 2026](https://profit.pakistantoday.com.pk/2026/02/10/pakistans-power-regulator-ends-net-metering-for-solar-consumers-shifts-to-net-billing-model) and [pv magazine](https://www.pv-magazine.com/?p=334042)

## About

By Hassan Yousaf, B.Sc. Mechanical Engineering, UET Lahore.

"""
pv.py - Solar (PV) energy for every house in our community.

For each house and each hour:
    PV energy (kWh) = irradiance (W/m2) / 1000 * roof size (kWp) * PR

Forecast = PVGIS average May day in Turin   (what we expect)
Actual   = a real day, 10 May 2023, Turin   (what really happened)
"""

import pandas as pd

PR = 0.85                 # performance ratio (system losses)
ACTUAL_DAY = "20230510"   # the real day we simulate
UTC_TO_ITALY = 2          # PVGIS uses UTC; Italy in May is UTC+2


def read_forecast_irradiance():
    """24 hourly irradiance values (W/m2) of the average May day."""
    table = pd.read_csv("data/pvgis_daily_may_turin.csv",
                        sep=r"\t+", engine="python", skiprows=7, nrows=24)
    irradiance = list(table["G(i)"].astype(float))
    return shift_to_italian_time(irradiance)


def read_actual_irradiance():
    """24 hourly irradiance values (W/m2) of the real day."""
    table = pd.read_csv("data/pvgis_hourly_2023_turin.csv",
                        skiprows=8, skipfooter=12, engine="python")
    one_day = table[table["time"].str.startswith(ACTUAL_DAY)]
    # total irradiance on the panel = direct + diffuse + reflected
    irradiance = list(one_day["Gb(i)"] + one_day["Gd(i)"] + one_day["Gr(i)"])
    return shift_to_italian_time(irradiance)


def shift_to_italian_time(values):
    """Move the last 2 hours to the front, so hour 0 = midnight in Italy."""
    return values[-UTC_TO_ITALY:] + values[:-UTC_TO_ITALY]


def make_pv_table(irradiance, houses):
    """Table: one row per house, one column per hour, values in kWh."""
    rows = {}
    for house_id, roof_kwp in zip(houses["id"], houses["kwp"]):
        rows[house_id] = [g / 1000 * roof_kwp * PR for g in irradiance]
    return pd.DataFrame.from_dict(rows, orient="index").round(3)


if __name__ == "__main__":
    houses = pd.read_csv("data/community.csv")   # made by Alireza

    pv_forecast = make_pv_table(read_forecast_irradiance(), houses)
    pv_actual = make_pv_table(read_actual_irradiance(), houses)

    pv_forecast.to_csv("data/pv_forecast.csv")
    pv_actual.to_csv("data/pv_actual.csv")

    print("Forecast total:", round(pv_forecast.values.sum(), 1), "kWh")
    print("Actual total:  ", round(pv_actual.values.sum(), 1), "kWh")

"""Grid tariffs for the Prosumer Community Simulator.

Two hourly price lists (24 values, hour 0 = 00:00-01:00):
  - buy price:  what a prosumer pays to import from the grid (F1/F2/F3 bands)
  - sell price: what a prosumer gets for exporting PV (GSE "Ritiro Dedicato")

Every community trade price must satisfy: sell <= trade price <= buy.

Source: Hosseini, Lecture 5 (L5-MH-SG-ElectricityMarket.pdf).
"ASSUMPTION" marks values that are not in L5 (typical Italian figures).
"""

# Time bands (L5 slide 60):
#   F1: Mon-Fri 08-19
#   F2: Mon-Fri 07-08 and 19-23; Sat 07-23
#   F3: Mon-Sat 23-07; Sundays and holidays all day

# Buy price parts, EUR/kWh (L5 slide 55, ARERA Q4 2026, 3 kW household, no VAT)
ENERGY_PRICE = 0.2764
TRANSPORT_PRICE = 0.0147
SYSTEM_PRICE = 0.0315

# ASSUMPTION: L5 gives no per-band price, so the energy price is scaled
# per band like typical Italian "trioraria" offers.
BAND_FACTOR = {"F1": 1.10, "F2": 1.03, "F3": 0.90}

# Sell price, EUR/kWh (L5 slides 50-52): RID pays the zonal MGP price;
# L5's illustrative example uses 80 EUR/MWh.
DEFAULT_SELL_PRICE = 0.08


def get_time_bands(day_type="weekday"):
    """Return 24 band names. day_type: "weekday", "saturday" or "sunday" (also holidays)."""
    bands = []
    for hour in range(24):
        if day_type == "weekday":
            if 8 <= hour < 19:
                bands.append("F1")
            elif hour == 7 or 19 <= hour < 23:
                bands.append("F2")
            else:
                bands.append("F3")
        elif day_type == "saturday":
            bands.append("F2" if 7 <= hour < 23 else "F3")
        elif day_type == "sunday":
            bands.append("F3")
        else:
            raise ValueError("day_type must be 'weekday', 'saturday' or 'sunday'")
    return bands


def get_grid_buy_prices(day_type="weekday"):
    """Return 24 buy prices: energy x band factor + transport + system."""
    return [
        round(ENERGY_PRICE * BAND_FACTOR[band] + TRANSPORT_PRICE + SYSTEM_PRICE, 4)
        for band in get_time_bands(day_type)
    ]


def get_grid_sell_prices(zonal_prices=None):
    """Return 24 sell prices: the given hourly zonal prices, or the flat L5 value."""
    if zonal_prices is None:
        return [DEFAULT_SELL_PRICE] * 24
    if len(zonal_prices) != 24:
        raise ValueError("zonal_prices must have 24 values, one per hour")
    return [round(float(p), 4) for p in zonal_prices]


if __name__ == "__main__":
    bands = get_time_bands("weekday")
    buy = get_grid_buy_prices("weekday")
    sell = get_grid_sell_prices()
    print("Hour  Band  Buy (EUR/kWh)  Sell (EUR/kWh)")
    for hour in range(24):
        print(f"{hour:4d}  {bands[hour]:4s}  {buy[hour]:13.4f}  {sell[hour]:14.4f}")

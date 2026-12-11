"""Quick checks for src/market/tariffs.py. Run from the repo root with: python -m pytest"""
from src.market.tariffs import get_time_bands, get_grid_buy_prices, get_grid_sell_prices


def test_24_values():
    assert len(get_grid_buy_prices()) == 24
    assert len(get_grid_sell_prices()) == 24


def test_weekday_bands_match_L5():
    bands = get_time_bands("weekday")
    assert bands[3] == "F3"    # night
    assert bands[7] == "F2"    # 07-08
    assert bands[12] == "F1"   # midday
    assert bands[20] == "F2"   # evening
    assert bands[23] == "F3"   # 23-24


def test_weekend_bands():
    assert set(get_time_bands("sunday")) == {"F3"}
    assert "F1" not in get_time_bands("saturday")


def test_sell_always_below_buy():
    for day in ("weekday", "saturday", "sunday"):
        buy = get_grid_buy_prices(day)
        sell = get_grid_sell_prices()
        assert all(s < b for s, b in zip(sell, buy))

#!/usr/bin/env python3
"""
SSR Sovereign Studio — Free Daily Price Sync (GitHub Actions)
Fetches end-of-day Bursa Malaysia (.KL), US equities/ETFs, and USD/MYR via yfinance.
Zero API keys, zero personal holdings, fail-safe merge with previous snapshot.
"""
import json
import math
import os
from datetime import datetime, timezone, timedelta

import yfinance as yf

OUT_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "live_prices.json")

COUNTER_TICKERS = {
    "5296_MRDIY": "5296.KL",
    "NASDAQ_NVDA": "NVDA",
    "NASDAQ_SPCX": "SPCX",
    "1155_MAYBANK": "1155.KL",
    "1023_CIMB": "1023.KL",
    "5285_SDGUTHRIE": "5285.KL",
    "1066_RHBBANK": "1066.KL",
    "1295_PBBANK": "1295.KL",
    "4197_SIME": "4197.KL",
    "5326_99SMART": "5326.KL",
    "5183_PCHEM": "5183.KL",
    "5819_HLBANK": "5819.KL",
    "5347_TENAGA": "5347.KL",
    "5238_AAGB": "5238.KL",
}

ETF_TICKERS = {
    "0828EA_GOLDETF": "0828EA.KL",
    "US_GLD": "GLD",
    "US_SLV": "SLV",
}


def load_existing(path):
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}
    return {}


def fetch_latest_close(symbol):
    """Return (spot_price, day_chg_pct) or (None, None) on failure."""
    try:
        tk = yf.Ticker(symbol)
        hist = tk.history(period="5d", auto_adjust=False)
        if hist is None or hist.empty or "Close" not in hist:
            return None, None
        closes = [float(x) for x in hist["Close"].dropna().tolist() if math.isfinite(float(x)) and float(x) > 0]
        if not closes:
            return None, None
        spot = round(closes[-1], 4)
        chg_pct = None
        if len(closes) >= 2 and closes[-2] > 0:
            chg_pct = round(((closes[-1] - closes[-2]) / closes[-2]) * 100.0, 2)
        return spot, chg_pct
    except Exception as exc:
        print(f"[WARN] Failed fetching {symbol}: {exc}")
        return None, None


def is_sane(new_val, old_val):
    if new_val is None or not math.isfinite(new_val) or new_val <= 0:
        return False
    if old_val and old_val > 0:
        # Guard against single-day Yahoo split/glitch spikes (> 45% jump)
        if abs(new_val - old_val) / old_val > 0.45:
            return False
    return True


def main():
    existing = load_existing(OUT_PATH)
    prev_counters = existing.get("counters", {})
    prev_etfs = existing.get("etfs", {})
    prev_fx = existing.get("usd_myr", 4.1763)

    now_utc = datetime.now(timezone.utc)
    now_myt = now_utc + timedelta(hours=8)

    # 1. FX Rate (USD/MYR)
    fx_spot, _ = fetch_latest_close("MYR=X")
    usd_myr = round(fx_spot, 4) if (fx_spot and 2.5 < fx_spot < 8.0) else prev_fx

    # 2. Counters
    out_counters = {}
    fresh_count = 0
    for cid, sym in COUNTER_TICKERS.items():
        old_entry = prev_counters.get(cid, {})
        old_spot = old_entry.get("spot")
        spot, chg = fetch_latest_close(sym)
        if is_sane(spot, old_spot):
            out_counters[cid] = {
                "symbol": sym,
                "spot": spot,
                "day_chg_pct": chg,
                "status": "fresh",
            }
            fresh_count += 1
        elif old_spot:
            out_counters[cid] = {
                "symbol": sym,
                "spot": old_spot,
                "day_chg_pct": old_entry.get("day_chg_pct"),
                "status": "carried_over",
            }

    # 3. Macro Hedge & Precious Metals ETFs
    out_etfs = {}
    for eid, sym in ETF_TICKERS.items():
        old_entry = prev_etfs.get(eid, {})
        old_spot = old_entry.get("spot")
        spot, chg = fetch_latest_close(sym)
        if is_sane(spot, old_spot):
            out_etfs[eid] = {
                "symbol": sym,
                "spot": spot,
                "day_chg_pct": chg,
                "status": "fresh",
            }
            fresh_count += 1
        elif old_spot:
            out_etfs[eid] = {
                "symbol": sym,
                "spot": old_spot,
                "day_chg_pct": old_entry.get("day_chg_pct"),
                "status": "carried_over",
            }

    payload = {
        "schema": "ssr_live_prices.v1",
        "source": "GitHub Actions (yfinance free tier)",
        "updated_utc": now_utc.strftime("%Y-%m-%d %H:%M UTC"),
        "updated_myt": now_myt.strftime("%Y-%m-%d %H:%M MYT"),
        "usd_myr": usd_myr,
        "fresh_count": fresh_count,
        "counters": out_counters,
        "etfs": out_etfs,
    }

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    print(f"Synced {fresh_count} symbols | USD/MYR={usd_myr} | Saved to {OUT_PATH}")


if __name__ == "__main__":
    main()

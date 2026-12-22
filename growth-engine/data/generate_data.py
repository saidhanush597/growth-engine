"""Simulate 50,000 users of a subscription app and load them into SQLite."""
import sqlite3
from pathlib import Path
import numpy as np
import pandas as pd

N = 50_000
rng = np.random.default_rng(42)  # fixed seed: same data every run

channels = ["organic", "paid_search", "paid_social", "referral"]
ch = rng.choice(channels, N, p=[0.35, 0.25, 0.30, 0.10])
# A/B test: onboarding checklist, assigned at random at signup
variant = rng.choice(["control", "checklist"], N)

base = pd.Series(ch).map({"organic": .42, "paid_search": .38,
                          "paid_social": .26, "referral": .52}).to_numpy()
activated = rng.random(N) < base + np.where(variant == "checklist", .03, 0)
m1 = rng.random(N) < np.where(activated, .55, .12)
m2 = m1 & (rng.random(N) < .70)
m3 = m2 & (rng.random(N) < .80)
paid = rng.random(N) < np.where(activated, .18, .02)
referred = rng.random(N) < np.where(paid, .15, .03)
dates = pd.Timestamp("2026-01-01") + pd.to_timedelta(rng.integers(0, 181, N), "D")

users = pd.DataFrame({
    "user_id": np.arange(1, N + 1), "signup_date": dates.strftime("%Y-%m-%d"),
    "channel": ch, "variant": variant, "activated": activated.astype(int),
    "active_m1": m1.astype(int), "active_m2": m2.astype(int),
    "active_m3": m3.astype(int), "paid": paid.astype(int),
    "referred": referred.astype(int)})

with sqlite3.connect(Path(__file__).parent / "growth.db") as con:
    users.to_sql("users", con, if_exists="replace", index=False)
print(f"Created {N:,} users")

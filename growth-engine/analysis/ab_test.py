import sqlite3
import pandas as pd
from statsmodels.stats.proportion import proportions_ztest, confint_proportions_2indep, proportion_effectsize
from statsmodels.stats.power import NormalIndPower
from common import ROOT

MIN_LIFT = 0.02  # smallest absolute lift worth shipping, set before reading results

def run():
    with sqlite3.connect(ROOT / "data" / "growth.db") as con:
        g = pd.read_sql("SELECT variant, COUNT(*) n, SUM(activated) x "
                        "FROM users GROUP BY variant", con).set_index("variant")
    t, c = g.loc["checklist"], g.loc["control"]
    pt, pc = t.x / t.n, c.x / c.n
    _, p = proportions_ztest([t.x, c.x], [t.n, c.n])
    lo, hi = confint_proportions_2indep(t.x, t.n, c.x, c.n, compare="diff")
    needed = NormalIndPower().solve_power(
        proportion_effectsize(pc + MIN_LIFT, pc), alpha=0.05, power=0.8)
    enough = min(t.n, c.n) >= needed
    ship = enough and p < 0.05 and pt - pc >= MIN_LIFT
    return {"control": pc, "checklist": pt, "lift": pt - pc, "ci_low": lo,
            "ci_high": hi, "p_value": p, "needed_per_group": int(needed) + 1,
            "decision": "SHIP" if ship else "DO NOT SHIP YET"}

if __name__ == "__main__":
    for k, v in run().items():
        print(f"{k}: {v:.4g}" if not isinstance(v, str) else f"{k}: {v}")

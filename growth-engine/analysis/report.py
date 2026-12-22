from common import query, ROOT
from unit_economics import economics
from ab_test import run

f, e, a = query("funnel").iloc[0], economics(), run()
best, worst = e.loc[e.ltv_to_cac.idxmax()], e.loc[e.ltv_to_cac.idxmin()]
memo = f"""# Growth memo (simulated data)

## Problem
Only {f.activated / f.signups:.1%} of signups activate.

## Experiment: onboarding checklist
Activation: {a['control']:.1%} (control) vs {a['checklist']:.1%} (checklist).
Lift: {a['lift'] * 100:.1f} points, 95% CI {a['ci_low'] * 100:.1f} to {a['ci_high'] * 100:.1f}, p = {a['p_value']:.2g}.
Decision: **{a['decision']}**

## Channels
Best LTV:CAC is {best.channel} ({best.ltv_to_cac}); weakest is {worst.channel} ({worst.ltv_to_cac}).
These depend on assumed costs, price and churn.

## Next steps
Check the effect on payment and retention, and test a smaller budget shift away from {worst.channel}.
"""
(ROOT / "reports" / "growth_memo.md").write_text(memo)
print(memo)

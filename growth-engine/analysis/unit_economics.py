from common import query

# Assumptions (USD). Change these and rerun.
COST_PER_SIGNUP = {"organic": 0.5, "paid_search": 6, "paid_social": 4, "referral": 2}
PRICE, MARGIN, CHURN = 10, 0.80, 0.08  # monthly price, gross margin, payer churn

def economics():
    df = query("channels")
    spend = df.signups * df.channel.map(COST_PER_SIGNUP)
    df["cac"] = (spend / df.payers).round(2)  # cost per paying customer
    df["ltv"] = round(PRICE * MARGIN / CHURN, 2)
    df["ltv_to_cac"] = (df.ltv / df.cac).round(1)
    df["payback_months"] = (df.cac / (PRICE * MARGIN)).round(1)
    return df

if __name__ == "__main__":
    print(economics().to_string(index=False))

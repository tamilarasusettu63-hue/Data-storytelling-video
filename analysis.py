"""Rebuild the portfolio charts from the included synthetic CSV."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "monthly_channel_performance.csv")
out = ROOT / "charts"
out.mkdir(exist_ok=True)

monthly = df.groupby("month", as_index=False)["revenue_usd"].sum()
plt.figure(figsize=(10, 5))
plt.plot(monthly["month"], monthly["revenue_usd"] / 1000, marker="o", linewidth=2.8)
plt.ylabel("Revenue (USD, thousands)")
plt.xlabel("2025")
plt.title("Revenue accelerated into the holiday quarter")
plt.grid(axis="y", alpha=.25)
plt.tight_layout()
plt.savefig(out / "01_revenue_trend.png", dpi=180)
plt.close()

df["half"] = df["month"].str[5:7].astype(int).map(lambda m: "H1" if m <= 6 else "H2")
conv = df.groupby(["channel", "half"])["conversion_rate_pct"].mean().unstack()
ax = conv.plot(kind="bar", figsize=(9, 5), width=.72)
ax.set_ylabel("Average conversion rate (%)")
ax.set_title("Paid Search conversion weakened in H2")
ax.legend(title="")
ax.grid(axis="y", alpha=.25)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(out / "02_conversion_by_channel.png", dpi=180)
plt.close()

agg = df.groupby("channel")[["revenue_usd", "marketing_spend_usd"]].sum()
agg["roas"] = agg["revenue_usd"] / agg["marketing_spend_usd"]
ax = agg["roas"].plot(kind="bar", figsize=(8, 5))
ax.set_ylabel("Revenue / marketing spend (x)")
ax.set_title("Organic delivers the strongest revenue-to-spend ratio")
ax.grid(axis="y", alpha=.25)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(out / "03_channel_efficiency.png", dpi=180)
plt.close()
print("Charts rebuilt in", out)

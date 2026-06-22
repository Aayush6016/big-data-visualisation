import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ── LOAD DATA ───────────────────────────────────
df = pd.read_csv("cars_data.csv")

print("── Dataset ──")
print(df)
print(f"\nTotal Cars: {len(df)}")
print(f"Average Price: ₹{df['price'].mean():,.0f}")

# Output folder banao
os.makedirs("charts", exist_ok=True)

# Style set karo
sns.set_theme(style="darkgrid")
plt.rcParams['figure.figsize'] = (10, 6)

# ── CHART 1 — Brand-wise Price Bar Chart ────────
plt.figure()
brand_price = df.groupby("brand")["price"].mean().sort_values(ascending=False)
colors = sns.color_palette("viridis", len(brand_price))
brand_price.plot(kind="bar", color=colors, edgecolor="black")
plt.title("Brand-wise Average Car Price", fontsize=16, fontweight="bold")
plt.xlabel("Brand", fontsize=12)
plt.ylabel("Price (₹)", fontsize=12)
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/brand_price.png", dpi=150)
plt.close()
print("\n✅ Chart 1 saved: brand_price.png")

# ── CHART 2 — Fuel Type Pie Chart ───────────────
plt.figure()
fuel_counts = df["fuel"].value_counts()
colors_pie = ["#ff6b6b", "#4ecdc4", "#45b7d1"]
plt.pie(fuel_counts, labels=fuel_counts.index, autopct="%1.1f%%",
        colors=colors_pie, startangle=90, shadow=True)
plt.title("Fuel Type Distribution", fontsize=16, fontweight="bold")
plt.tight_layout()
plt.savefig("charts/fuel_distribution.png", dpi=150)
plt.close()
print("✅ Chart 2 saved: fuel_distribution.png")

# ── CHART 3 — City-wise Car Count ───────────────
plt.figure()
city_counts = df["city"].value_counts()
sns.barplot(x=city_counts.index, y=city_counts.values,
            palette="magma")
plt.title("City-wise Car Count", fontsize=16, fontweight="bold")
plt.xlabel("City", fontsize=12)
plt.ylabel("Number of Cars", fontsize=12)
plt.tight_layout()
plt.savefig("charts/city_count.png", dpi=150)
plt.close()
print("✅ Chart 3 saved: city_count.png")

# ── CHART 4 — Price vs Mileage Scatter Plot ─────
plt.figure()
colors_fuel = {"Petrol": "#4ecdc4", "Diesel": "#ff6b6b", "Electric": "#45b7d1"}
for fuel, group in df.groupby("fuel"):
    plt.scatter(group["mileage"], group["price"],
                label=fuel, color=colors_fuel[fuel], s=100, edgecolors="black")
plt.title("Price vs Mileage by Fuel Type", fontsize=16, fontweight="bold")
plt.xlabel("Mileage (km/l)", fontsize=12)
plt.ylabel("Price (₹)", fontsize=12)
plt.legend()
plt.tight_layout()
plt.savefig("charts/price_vs_mileage.png", dpi=150)
plt.close()
print("✅ Chart 4 saved: price_vs_mileage.png")

# ── CHART 5 — Year-wise Average Price ───────────
plt.figure()
year_price = df.groupby("year")["price"].mean()
plt.plot(year_price.index, year_price.values,
         marker="o", color="#6c5ce7", linewidth=2.5, markersize=10)
plt.fill_between(year_price.index, year_price.values, alpha=0.2, color="#6c5ce7")
plt.title("Year-wise Average Car Price", fontsize=16, fontweight="bold")
plt.xlabel("Year", fontsize=12)
plt.ylabel("Average Price (₹)", fontsize=12)
plt.tight_layout()
plt.savefig("charts/year_price.png", dpi=150)
plt.close()
print("✅ Chart 5 saved: year_price.png")

print("\n🎉 All charts saved in /charts folder!")
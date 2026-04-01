import os
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("figures", exist_ok=True)

df = pd.read_csv("outputs/basin_summary.csv")

# Plot 1: Climate Stress vs Productivity
plt.figure(figsize=(7,5))
plt.scatter(df["climate_stress_index"], df["productivity_index"])
for _, row in df.iterrows():
    plt.text(row["climate_stress_index"], row["productivity_index"], row["basin_id"], fontsize=8)
plt.xlabel("Climate Stress Index")
plt.ylabel("Productivity Index")
plt.title("Basin Climate Stress vs Productivity")
plt.tight_layout()
plt.savefig("figures/stress_vs_productivity.png", dpi=300)
plt.close()

# Plot 2: Basin comparison
df_sorted = df.sort_values("hydro_eco_index", ascending=False)

plt.figure(figsize=(8,5))
plt.bar(df_sorted["basin_id"], df_sorted["hydro_eco_index"])
plt.xlabel("Basin")
plt.ylabel("Hydro-Ecological Index")
plt.title("Basin Comparison of Integrated Hydro-Ecological Conditions")
plt.tight_layout()
plt.savefig("figures/basin_comparison.png", dpi=300)
plt.close()

print("Figures saved in /figures")

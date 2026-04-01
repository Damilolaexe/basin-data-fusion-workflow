import os
import pandas as pd

os.makedirs("outputs", exist_ok=True)

veg = pd.read_csv("data/vegetation_data.csv")
clim = pd.read_csv("data/climate_data.csv")
hyd = pd.read_csv("data/hydrology_data.csv")

df = veg.merge(clim, on="basin_id").merge(hyd, on="basin_id")
df.to_csv("outputs/integrated_basin_data.csv", index=False)

print("Integrated dataset saved to outputs/integrated_basin_data.csv")
print(df.head())

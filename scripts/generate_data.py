import os
import pandas as pd
import numpy as np

os.makedirs("data", exist_ok=True)

np.random.seed(42)
basins = [f"B{i}" for i in range(1, 9)]

vegetation = pd.DataFrame({
    "basin_id": basins,
    "ndvi": np.round(np.random.uniform(0.45, 0.80, len(basins)), 2)
})

climate = pd.DataFrame({
    "basin_id": basins,
    "temp_c": np.round(np.random.uniform(18, 28, len(basins)), 1),
    "vpd_kpa": np.round(np.random.uniform(0.8, 2.1, len(basins)), 1),
    "precip_mm": np.random.randint(70, 160, len(basins))
})

hydrology = pd.DataFrame({
    "basin_id": basins,
    "runoff_index": np.round(np.random.uniform(0.25, 0.60, len(basins)), 2),
    "baseflow_index": np.round(np.random.uniform(0.40, 0.75, len(basins)), 2)
})

vegetation.to_csv("data/vegetation_data.csv", index=False)
climate.to_csv("data/climate_data.csv", index=False)
hydrology.to_csv("data/hydrology_data.csv", index=False)

print("Sample datasets created in /data")

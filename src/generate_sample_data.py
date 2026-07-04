import numpy as np
import pandas as pd
from pathlib import Path

np.random.seed(42)

OUTPUT_DIR = Path(__file__).resolve().parents[1] / "data_sample"
OUTPUT_DIR.mkdir(exist_ok=True)

n = 240
regions = ["north", "south", "east", "west"]

cluster_centers = {
    "north": (48, 125, 0.72, 0.55, 0.38),
    "south": (47, 126, 0.48, 0.72, 0.62),
    "east": (49, 128, 0.61, 0.43, 0.78),
    "west": (50, 123, 0.35, 0.68, 0.45),
}

rows = []
for i in range(n):
    region = np.random.choice(regions)
    lat, lon, productivity, climate_index, soil_index = cluster_centers[region]
    rows.append({
        "sample_id": f"S{i+1:04d}",
        "latitude": np.random.normal(lat, 0.45),
        "longitude": np.random.normal(lon, 0.65),
        "productivity_index": np.clip(np.random.normal(productivity, 0.08), 0, 1),
        "climate_index": np.clip(np.random.normal(climate_index, 0.10), 0, 1),
        "soil_index": np.clip(np.random.normal(soil_index, 0.09), 0, 1),
        "vegetation_index": np.clip(np.random.normal((productivity + climate_index) / 2, 0.10), 0, 1),
    })

df = pd.DataFrame(rows)

for col in ["productivity_index", "climate_index", "soil_index", "vegetation_index"]:
    idx = np.random.choice(df.index, size=4, replace=False)
    df.loc[idx, col] = np.nan

df.to_csv(OUTPUT_DIR / "sample_spatial_data.csv", index=False)
print(f"Sample data saved to: {OUTPUT_DIR / 'sample_spatial_data.csv'}")

# Name: Rohit Kumar Gope
# Roll No: Erp-RU-25-11202
# Unit: 4
# Question: 4.3

import numpy as np

np.random.seed(42)
cities = ["Delhi", "Mumbai", "Chennai", "Kolkata"]

data = np.random.randint(20, 100, size=120).astype(float)   # 1D array
data[[5, 40, 77]] = -1                                      # invalid readings
matrix = data.reshape(30, 4)
weekly = data[:120].reshape(3, 10, 4)   # (3, 10, 4) view as required
print("Shape 1D:", data.shape, "| Matrix:", matrix.shape, "| Weekly:", weekly.shape)

# Replace invalid values with masked median
mask = matrix < 0
valid_median = np.median(np.ma.masked_array(matrix, mask).compressed())
matrix[mask] = valid_median
print("Invalid entries replaced with median:", valid_median)

# Row-wise / column-wise statistics
print("\nColumn-wise (per city):")
for i, c in enumerate(cities):
    col = matrix[:, i]
    print(f"  {c:<8} sum={col.sum():.0f} mean={col.mean():.2f} std={col.std():.2f} "
          f"best day={col.argmax() + 1}")
print("Row-wise: first 5 daily totals:", matrix.sum(axis=1)[:5])
print("Row-wise: first 5 daily means :", matrix.mean(axis=1)[:5].round(2))

# Slicing
print("\nWeek 2 (days 8-14), Mumbai:", matrix[7:14, 1])
print("Block weekly[1, :3, :2]:\n", weekly[1, :3, :2])

# Boolean indexing: outliers above the 90th percentile
p90 = np.percentile(matrix, 90)
print(f"\n90th percentile = {p90:.2f}; outliers: {matrix[matrix > p90]}")

# Broadcasting
share = matrix / matrix.sum(axis=1, keepdims=True) * 100
print("Percentage share (first 3 days):\n", share[:3].round(2))
with_tax = matrix * 1.18
print("After 18% tax (first row):", with_tax[0].round(2))
normalized = (matrix - matrix.mean(axis=0)) / matrix.std(axis=0)
print("Normalized column means ~0:", normalized.mean(axis=0).round(6))

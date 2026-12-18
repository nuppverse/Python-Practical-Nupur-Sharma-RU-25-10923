# Name: Nupur Sharma
# Roll Number: RU-25-10923
# Unit: 4
# Question Number: 4.3

import numpy as np

np.random.seed(42)
data = np.random.randint(10, 501, 120)
sales = data.reshape(30, 4)
weekly_view = sales.reshape(3, 10, 4)

print("30-day data (30 x 4):\n", sales)
print("\nWeekly view (3 x 10 x 4):\n", weekly_view)
print("\nRow-wise totals:", sales.sum(axis=1))
print("Column-wise totals:", sales.sum(axis=0))
print("Column means:", sales.mean(axis=0).round(2))
print("Column standard deviations:", sales.std(axis=0).round(2))
print("Highest-value store index per day:", sales.argmax(axis=1))

print("\nWeek 1 data:\n", weekly_view[0])
print("Store 2 values for all days:", sales[:, 1])

threshold = np.percentile(sales, 90)
outliers = sales[sales > threshold]
print(f"\n90th percentile: {threshold:.2f}")
print("Values above 90th percentile:", outliers)

# Broadcasting: calculate each store's percentage share for every day.
row_totals = sales.sum(axis=1, keepdims=True)
shares = np.divide(sales, row_totals, out=np.zeros_like(sales, dtype=float),
                   where=row_totals != 0) * 100
print("\nDaily percentage shares (%):\n", shares.round(2))

# Demonstrate handling invalid values using masked-array medians.
sample = sales.astype(float)
sample[0, 0] = np.nan
sample[5, 2] = np.nan
masked = np.ma.masked_invalid(sample)
column_medians = np.ma.median(masked, axis=0).filled(0)
rows, cols = np.where(np.isnan(sample))
sample[rows, cols] = column_medians[cols]
print("\nInvalid values replaced with column medians:")
print(sample[:6])

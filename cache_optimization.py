import time
import numpy as np

# Create large 2D array
size = 2000
matrix = np.random.rand(size, size)

print(f"Matrix size: {size} x {size}")

# -------------------------------
# Poor cache locality (column-wise access)
# -------------------------------
start = time.perf_counter()

sum_col = 0
for j in range(size):
    for i in range(size):
        sum_col += matrix[i, j]

end = time.perf_counter()
col_time = end - start

print("Column-wise access time:", col_time)

# -------------------------------
# Optimized cache locality (row-wise access)
# -------------------------------
start = time.perf_counter()

sum_row = 0
for i in range(size):
    for j in range(size):
        sum_row += matrix[i, j]

end = time.perf_counter()
row_time = end - start

print("Row-wise access time:", row_time)

# -------------------------------
# Performance Comparison
# -------------------------------
difference = col_time - row_time

print("\nPerformance Improvement:", difference, "seconds faster")

if row_time < col_time:
    print("Row-wise access is faster due to better cache locality.")
else:
    print("Unexpected result: check system/environment.")
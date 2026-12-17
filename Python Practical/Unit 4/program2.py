
# Unit 4 - Question 4.3
# NumPy Matrix Analyzer

import numpy as np

data = np.random.randint(100, 500, 120).astype(float)

matrix = data.reshape(30, 4)

matrix[2, 1] = np.nan
matrix[10, 2] = np.nan

print("Original Matrix:\n", matrix)

for i in range(4):
    median = np.nanmedian(matrix[:, i])
    matrix[np.isnan(matrix[:, i]), i] = median

print("\nCleaned Matrix:\n", matrix)

weekly = matrix.reshape(3, 10, 4)

print("\nWeekly Matrix Shape:", weekly.shape)

print("\nDaily Sum:", np.sum(matrix, axis=1))
print("Daily Mean:", np.mean(matrix, axis=1))
print("Daily Standard Deviation:", np.std(matrix, axis=1))

print("\nStore Total:", np.sum(matrix, axis=0))
print("Store Average:", np.mean(matrix, axis=0))
print("Store Standard Deviation:", np.std(matrix, axis=0))

print("\nMaximum Store Index:", np.argmax(matrix, axis=1))

print("\nFirst Week:\n", weekly[0])
print("\nFirst Store:\n", matrix[:, 0])

threshold = np.percentile(matrix, 90)
outliers = matrix[matrix > threshold]

print("\n90th Percentile:", threshold)
print("Outliers:", outliers)

total = np.sum(matrix, axis=1, keepdims=True)
percentage = (matrix / total) * 100

print("\nPercentage Share:\n", percentage)

tax = matrix * 0.05

print("\nValues with 5% Tax:\n", matrix + tax)


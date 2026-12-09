import numpy as np

arr = np.array([10, 20, 30, 40, 50, 60])

print("Original Array:", arr)

# Accessing elements
print("First Element:", arr[0])
print("Last Element:", arr[-1])

# Slicing
print("First Three Elements:", arr[0:3])
print("Elements from Index 2:", arr[2:])

# Updating elements
arr[1] = 100
print("Updated Array:", arr)

# Two-dimensional array
matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("Matrix:")
print(matrix)

print("Element at row 1, column 2:", matrix[1, 2])
print("First Row:", matrix[0])

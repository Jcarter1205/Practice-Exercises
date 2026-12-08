
# Pandas Series Functions Practice Exercise

# Task 1: Import the required libraries
import pandas as pd
import numpy as np

# Task 2: Create a Pandas Series
numbers = pd.Series([10, 20, 30, 20, np.nan])

# Task 3: Display the original Series
print("Original Series:")
print(numbers)

# Task 4: Calculate statistical values
print("\nStatistical Functions:")

print("Sum:", numbers.sum())
print("Mean:", numbers.mean())
print("Maximum:", numbers.max())
print("Minimum:", numbers.min())

# Task 5: Display the first three values
print("\nFirst Three Values:")
print(numbers.head(3))

# Task 6: Identify and replace missing values
print("\nIdentify Missing Values:")
print(numbers.isnull())

print("\nReplace Missing Values with 0:")
filled_numbers = numbers.fillna(0)
print(filled_numbers)

# Task 7: Sort the Series values
print("\nSorted Series:")
print(numbers.sort_values())

# Task 8: Count repeated values
print("\nValue Counts:")
print(numbers.value_counts())

# Task 9: Run the program and examine the output
# The output above displays the results of each function.

# Task 10: Comments throughout this program explain
# what each Pandas Series function does.

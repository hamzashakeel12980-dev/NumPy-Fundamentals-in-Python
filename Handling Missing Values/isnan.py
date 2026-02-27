#np.isnan(array) will return a boolean array of the same shape as the input array, where each element is True if the corresponding element in the input array is NaN (Not a Number) and False otherwise. This function is useful for identifying missing or undefined values in a dataset.

import numpy as np

arr = np.isnan([1, 2, np.nan, 4, np.nan, 6])
print(arr)  # Output: [False False  True False  True]
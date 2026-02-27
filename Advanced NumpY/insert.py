#insert - insert values into an array at specified index
"""
np.insert(array, index, value, asix = None)
array - original array
index - index where the value will be inserted
axis - axis along which to insert the values. If None, the array is flattened before insertion.
value - value to be inserted. It can be a single value or an array of values.
axis = 0, row-wise insertion
axis = 1, column-wise insertion

"""

import numpy as np
arr = np.array([10, 20, 30, 40, 50])
print(arr)
new_arr = np.insert(arr, 2,25)
print(new_arr)
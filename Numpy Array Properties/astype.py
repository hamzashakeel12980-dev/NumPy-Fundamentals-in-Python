#astype - change data type of array elements
import numpy as np
arr = np.array([1,2,3,4,5])
print(arr.dtype)
arr_float = arr.astype(float)
print(arr_float)
arr_str = arr.astype(str)
print(arr_str) 
print(arr_str.dtype)
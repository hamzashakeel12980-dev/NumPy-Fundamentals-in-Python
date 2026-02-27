#remove - remove elements from an array at specified indices delete(arr, index)
import numpy as np
arr = np.array([1,2,4,5,6])
new_arr = np.delete(arr,2)
print(new_arr)
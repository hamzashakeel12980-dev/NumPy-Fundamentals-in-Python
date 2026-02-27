# np.concatenate - join two or more arrays along an axis
# np.concatenate((array1, array2, ...), axis = 0)
# axis = 0, row-wise concatenation
# axis = 1, column-wise concatenation (for 2D arrays)
import numpy as np
arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])
concate_arr = np.concatenate((arr1, arr2), axis = 0) # axis = 0 for 1D array
print(concate_arr)
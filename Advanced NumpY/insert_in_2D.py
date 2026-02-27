#insert in 2d array
import numpy as np
arr_2d = np.array([[1,2,3],
                   [4,5,7]])
new_arr = np.insert(arr_2d, 1, [6,9,2], axis = 0)
print(new_arr)
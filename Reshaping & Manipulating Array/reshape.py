#reshape (row, column) - change the shape of an array without changing its data 
# specify new shape if dimesions are matched

import numpy as np
arr = np.array([1,2,3,4,5,6,7,8])
reshaped_arr = arr.reshape(2,4)
print(reshaped_arr)
"""
np.split - split an array into multiple sub-arrays
np.split(array, indices_or_sections, axis = 0)

np.hsplit - split an array into multiple sub-arrays horizontally (column-wise)
np.hsplit(array, indices_or_sections)

np.vsplit - split an array into multiple sub-arrays vertically (row-wise)
np.vsplit(array, indices_or_sections)

"""

import numpy as np
arr = np.array([10,20,30,40,50,60,70,80])
print(np.split(arr, 2)) # split into 2 equal sub-arrays

"""
stacking
vertically stack - np.vstack((array1, array2, ...))
horizontally stack - np.hstack((array1, array2, ...))

vstack() - stack arrays vertically (row-wise)
hstack() - stack arrays horizontally (column-wise)

"""
import numpy as np
arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])

print(np.vstack((arr1, arr2))) # vertical stack
print(np.hstack((arr1, arr2))) # horizontal stack

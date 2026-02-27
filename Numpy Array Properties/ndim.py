#ndim stand for number of dimensions in the array. It returns an integer value representing the number of dimensions in the array.
import numpy as np
arr_1d = np.array([1,2,3,4,5])
print(arr_1d.ndim)
arr_2d = np.array([[1,2,4],
                   [4,5,6]])
print(arr_2d.ndim)
arr_3d = np.array([[[1,2,3]],
                  [[2,5,6]],
                  [[2,4,9]],
                  [[2,4,5]]])
print(arr_3d.ndim)
#np.infinity is a special floating-point value that represents positive infinity. It is used to represent values that are larger than any finite number. In NumPy, you can use np.isinf() to check for infinity values in an array.
# 10^1000
# 1/0
import numpy as np

arr = np.array([1, 2, np.inf, 4, -np.inf, 6])

print(np.isinf(arr))
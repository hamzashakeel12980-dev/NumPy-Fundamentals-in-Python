#maths operation perform in array
import numpy as np
arr1 = np.array([1,2,3])
arr1 = arr1 + 5
print(arr1)
arr2 = np.array([4,5,6])
arr2 = arr2 + 10
print(arr2)
#element-wise addition
add = arr1 + arr2
print("Addition:", add)
#element-wise subtraction
sub = arr1 - arr2
print("Subtraction:", sub)
#element-wise multiplication
mul = arr1 * arr2
print("Multiplication:", mul)
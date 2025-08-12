import numpy as np

arr = np.array([1,2,3,4,5,90,8,67,54,3,1])

filter_arr = arr> 10

print(arr[filter_arr])
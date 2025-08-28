import numpy as np
arr= np.array([[1,4,5],[23,2,424],[2,3,4]])
print(arr.flatten())#doesnot affect original arrays just a copy
print(arr.ravel())#affects original array
# print(arr.reshape(3,3))

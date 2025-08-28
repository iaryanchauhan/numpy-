import numpy as np
arr= np.array([[1,4,5],[23,2,424]])
print(arr)
print(" ")

w=np.insert(arr, 1 ,[2,5,9], axis=0)
print(w)
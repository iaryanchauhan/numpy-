import numpy as np
arr1 = np.array([[1,2,31],[4,5,6]])
arr2 = np.array ([1,2]) 
w=arr2.reshape(2,1)
result = arr1+w
print(result)
print(w)
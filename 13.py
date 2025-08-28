#Boolean Masking
import numpy as np
arr= np.array([1,4,5,7,6])
print(arr[arr%2==0])
print(arr[arr>5])
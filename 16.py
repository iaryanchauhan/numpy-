import numpy as np
arr= np.array([1,4,5,7,9,89])
w=np.insert(arr,0,9,axis=None)#(array,index,value,axis 0/1)
print(arr)
print(w)
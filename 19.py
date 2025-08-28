import numpy as np
arr1= np.array([1,4,5,7,9,89])
arr2= np.array([0,2,23,2,5,4])
w=np.concatenate((arr1,arr2),axis=0)
print(w)
stacked = np.vstack((arr1, arr2))
print("Stacked:\n", stacked)

splitted = np.vsplit(stacked, 2)
print("Splitted:\n", splitted)
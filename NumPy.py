#For making or defining three-dimensional array

import numpy as np

val = np.array([1,2,3])
print(val)

#We can store hetrogenous array in numpy
hetarr = np.array([1,2,5,9.6,'tansh'])
print(hetarr)

newarr = np.linspace(10,20,5)      #Elements bw 10 and 20 break into 5 equal parts and an array is made
print(newarr)

new2 = np.arange(10,20,2)     #Start from 10, with AP of 2 before 20(excluded)
print(new2)

all10 = np.ones(10)     #array of ten elements as '1'
print(all10)

all5 = np.full(10,5)      #all 10 elements are 5
print(all5)


#Multi-dimensional array in NumPy

zero = np.array(10)    #zero-dimensional array
print(zero)

one = np.array([1,2,3,4,5])      #one-dimensional array
print(one)

two = np.array([[1,2,3],[4,5,6],[7,8,9]])       #two-dimesnsional array
print(two)

three = np.array([[[1,2],[2,3]],[[5,6],[7,8]]])      #three-dimensional array
print(three)
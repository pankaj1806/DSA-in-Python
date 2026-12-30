#Arrays in python(Using Python Array Module)
import array
val = array.array('i',[1,2,3,4,5,6])         #'i' for defining array of integer type
# print(val) 

for i in range(0,6):
    print(val[i],end=" ")
    
print()

for x in val:
    print(x,end=",")
    
print()

val.reverse()     #reverse the array
for i in val:
    print(i,end=",")

print()

val.insert(1,40)       #insert 40 at index 1
for i in val:
    print(i,end=",")

print()

val.append(100)     #100 placed in last place
val[2] = 200        #overwriting the value
print(val)

copyArray = array.array(val.typecode,(x for x in val))       #Copy array val
print(copyArray)        

copyArray.pop(3)      #remove third index from copyArray
print(copyArray)

copyArray.remove(100)    #remove 100 from copyArray

abc = val[2:5]       #slicing of array
print(abc)

arr1 = val[::-1]    #reverse array
print(arr1)


# Making array from user input

arr2 = array.array('i',[])        #define a empty array
n = int(input("Size of array: "))
for i in range(0,n):
    m = int(input("Enter array elements: "))
    arr2.append(m)
    
print(arr2)

print(arr2.index(36))      #print index of 36 in arr2
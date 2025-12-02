import numpy as np
#exercise 1:
A = np.array([1, 2, 3])
B = np.array([4, 5, 6])
C = np.add(A, B)
print(C)

#exercise 2:
x = np.array([0,np.pi/2,np.pi])
print(x)

#exercise 3:

def mypower(x, p):
    return np.power(x, p)

A = np.array([1,2,3,4,5])
B = mypower(A, 3)
print(B)

#exercise 4:
A = np.array([1, np.e, np.e**2])
print(np.log(A))

#exercise 5:
A = np.array([-1,-2,-3])
B = np.absolute(A)
print(B)

#exercise 6:
A = np.array([2.1,3.6,-2.5,-3.9])
B = np.around(A)
print(B)

#exercise 7 and 8:
A = np.array([2.9,3.1,-2.2,-3.7])
x = np.array([2.1, 3.3, -2.8, -3.2])
B = np.floor(A)
C = np.ceil(x)
print(B)
print(C)

#exercise 9:
A = np.array([2.9, 3.7, -2.3, -3.6])
B = np.trunc(A)
print(B)

#exercise 10:
A = np.array([2.123, 3.136, -2.987, -3.212])
B = np.around(A, 2)
print(B)

#exercise 11:
A = np.array([1,2,3,4,5])
B = np.add(A,A)
print(B)    

#exercise 12:
B = np.array([[1, 2], [3, 4], [5, 6]])
C = np.sum(B, axis=0)
print(C)

#exercise 13:
C = np.array([4, 5, 6])
d = np.cumsum(C)
print(d)

#exercise 14:
E = np.array([1, 2, 3])
F = np.array([4, 5, 6])
w = 0.5
add = np.add(E * w,F)
print(add)

#exercise 15:
A = np.array([0, np.pi/6, np.pi/4, np.pi/3, np.pi/2])
print(np.sin(A))

#exercise 16:
B = np.arange(0, 2*np.pi, np.pi/4)
print(np.cos(B))

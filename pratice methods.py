import numpy as np
# arr=np.array([1,2,3,4,5,6,7,8,9])
# print(np.shape(arr))
# print(np.ndim(arr))
# # print(np.dtype(arr))
# print(np.size(arr))


# Create a 2×3 NumPy array of all zeros and all ones.
# Then print both arrays and their data types

# zeros=np.zeros((2,3))
# print(zeros)
# ones=np.ones((2,3))
# print(ones)


# 3. Reshaping & Memory

# Take the array you made in problem #2 (0–9) and reshape it into a 2×5 array.
# Then check and print the memory size (in bytes) of the reshaped array.
# (Hint: use .nbytes)

# ar=np.array([1,2,3,4,5,6,7,8,9])
# # print(np.reshape(ar))
# print(np.dtype(ar))


# arr=np.array([1,2,3,4,5,6,7,8,9])
# if(arr%2==0):
#     print(arr.all(arr))


# arr=np.random.randint(1,10,size=(3,3))
# print(arr)
# print(np.sum(arr))
# print(np.mean(arr))
# print(np.std(arr))
# print(np.max(arr))

# a = np.array([[1, 2, 3]])
# b = np.array([[4, 5, 6],[3,4,5],[5,6,7]])
# print(np.hstack(a))
# print(np.vstack(a))
# print(np.vstack(b))

# ary=np.array([[1,2,3],[4,5,6]])
# print(np.ndim(ary))
# print(np.ravel(ary))


# a1=np.array([[12,34,56,78,90,12,43,65],
#              [90,89,78,67,56,45,34,78],
#              [12,34,56,78,98,87,66,45],
#              [23,45,76,89,56,34,23,78]])
# print(np.shape(a1))
# print(a1)
# print(a1[::-1])
# print(a1[2,:])
# print(a1[:,2])
# print(a1[:,:])
# print(a1[3,5])
# print(a1[:,7])

arr = np.array([10, 20, 30, 40, 50, 60])
# Your code here
print(arr[4])
print(arr[1:4])
print(arr[::2])
print(arr[-3:])
print(arr[::-1])

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])
print(matrix[1,1])
print(matrix[1,2])
print(matrix[:2,:])
print(matrix[1:,:1])


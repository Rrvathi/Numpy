import numpy as np
arr=np.array([[1,2,3],[4,5,6]])
# print(arr)
# import numpy as np
# arr=np.array([[1,2,3],[4,5,6]])
# print(np.sqrt(arr))
# print(np.exp(arr))
# print(np.sin(arr))
# print(np.cos(arr))
# print(np.sum([arr]))
# print(np.min(arr))
# print(np.max(arr))
# print(np.mean(arr))
# print(np.median(arr))
# print(np.std(arr))
# print(np.shape(arr))
# print(np.ndim(arr))
# # print(np.dtype(arr))
# print(np.size(arr))


#speacial Arrays
zeros=np.zeros((2,3))
print(zeros)
ones=np.ones((2,3))
print(ones)
full=np.full((2,3),7)
print(full)
ide=np.eye(3)
print(ide)

arr1=np.arange(0,12,2)
print(arr1)

lin=np.linspace(0,1,5)
print(lin)

rand=np.random.rand(2,3)
print(rand)

a=np.array([[1,2],[3,5],[4,6]])
b=np.array([[1,2],[3,4],[5,6]])
print(np.add(a,b))
print(np.subtract(a,b))
print(np.multiply(a,b))
print(np.divide(a,b))
print(np.power(a,b))
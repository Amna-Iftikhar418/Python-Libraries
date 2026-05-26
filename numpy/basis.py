# Numpy is used for numerical calculations,it store same type of data,faster then list,pandas,tensorflow,pytourch,scikit-learn built on numpy

# Create Array from List
import numpy as np
arr=np.array([1,2,3,4,5])
print(arr)

# Type of Array
print(type(arr))

# 0D Array
arr = np.array(10)
print(arr)

# 1D Array
arr = np.array([1, 2, 3])
print(arr)

# 2D Array
arr=np.array([[1,2,3],[4,5,6]])
print(arr.ndim)

# 3D Array
arr=np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
print(arr)
print(arr.ndim)

# Check Shape of Array
arr = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(arr.shape)

# Check Total Elements
print(arr.size)

# Check Data Type
print(arr.dtype)

# Array Indexing
arr = np.array([10, 20, 30])
print(arr[0])

arr = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(arr[1, 2])
print(arr[-1])

# Array Slicing
arr = np.array([1,2,3,4,5])
print(arr[1:4])


arr = np.array([
    [1,2,3],
    [4,5,6]
])

print(arr[:, 1:])

# Special NumPy Arrays

# Array of Zeros
arr = np.zeros((2,3))

print(arr)

# Array of Ones
arr = np.ones((2,2))

print(arr)

# Identity Matrix
arr = np.eye(3)

print(arr)

# Range Array
arr = np.arange(1, 10)

print(arr)
# Even Numbers
arr = np.arange(2, 20, 2)

print(arr)

# Linearly Spaced Values
arr = np.linspace(0, 10, 5)

print(arr)

# Reshaping Arrays
arr = np.array([1,2,3,4,5,6])
new_arr = arr.reshape(2,3)
print(new_arr)

# Flatten Array
arr = np.array([
    [1,2],
    [3,4]
])

print(arr.flatten())
print(arr.ravel())

# Mathematical Operations
a = np.array([1,2,3])
b = np.array([4,5,6])

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a + 10)

# Statistical Functions
arr = np.array([1,2,3,4,5])

print(np.mean(arr))
print(np.sum(arr))
print(np.max(arr))
print(np.min(arr))
print(np.std(arr))

# Random Arrays
arr = np.random.rand(3,3)

print(arr)

arr = np.random.randint(1, 10, (2,2))
print(arr)

# Copy vs View
arr = np.array([1,2,3])
x = arr.copy()
arr[0] = 100
print(x)
x = arr.view()
print(x)


# Iterating Through Array
arr = np.array([1,2,3])
for x in arr:
    print(x)



a = np.array([1,2])
b = np.array([3,4])
x=np.concatenate([a,b])
print(x)

arr = np.array([1,2,3,4,5,6])
print(np.array_split(arr, 3))

arr = np.array([3,1,2])
print(np.sort(arr))
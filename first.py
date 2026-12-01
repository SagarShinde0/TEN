
import numpy as np
A = np.array([[1, 2],
              [3, 4]])

B = np.array([[5, 6],
              [7, 8]])

print("Matrix A:")
print(A)

print("\nMatrix B:")
print(B)
print("\nMatrix Addition (A + B):")
print(A + B)
print("\nMatrix Multiplication (A @ B):")
print(A @ B)


v1 = np.array([1, 2, 3])
v2 = np.array([4, 5, 6])

print("\nDot Product:")
print(np.dot(v1, v2))

print("\nTranspose of A:")
print(A.T)


print("\nDeterminant of A:")
print(np.linalg.det(A))


print("\nInverse of A:")
print(np.linalg.inv(A))

eigenvalues, eigenvectors = np.linalg.eig(A)

print("\nEigenvalues:")
print(eigenvalues)

print("\nEigenvectors:")
print(eigenvectors)


arr = np.array([[[1, 2], [3, 4]],
                [[5, 6], [7, 8]]])

print("\n3D Array:")
print(arr)

print("\nArray Dimensions:")
print(arr.ndim)

print("\nArray Shape:")
print(arr.shape)

print("\nArray Size:")
print(arr.size)

print("\nArray Sum:")
print(np.sum(arr))

print("\nArray Mean:")
print(np.mean(arr))


x = np.arange(1, 13)

reshaped = x.reshape(3, 4)

print("\nReshaped Array:")
print(reshaped)

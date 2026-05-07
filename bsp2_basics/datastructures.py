from typing import Tuple
import numpy as np
    
def define_structures() -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
        Defines the two vectors v1 and v2 as well as the matrix M determined by your matriculation number.
    """
    ### STUDENT CODE
    # TODO: Implement this function.

    v1 = np.array([1, 1, 4])
    v2 = np.array([9, 2, 9])
    M = np.array([
        [1, 2, 4],
        [2, 9, 1],
        [9, 0, 9]
    ])
    
    ### END STUDENT CODE

    return v1, v2, M

def sequence(M : np.ndarray) -> np.ndarray:
    """
        Defines a vector given by the minimum and maximum digit of your matriculation number. Step size = 0.25.
    """
    ### STUDENT CODE
    # TODO: Implement this function.

    step = 0.25
    minNum = np.min(M)
    maxNum = np.max(M)
    result = np.arange(minNum, maxNum + step, step)

    ### END STUDENT CODE


    return result

def matrix(M : np.ndarray) -> np.ndarray:
    """
        Defines the 15x9 block matrix as described in the task description.
    """
    ### STUDENT CODE
    # TODO: Implement this function.

    pattern = np.array([
        [1, 0, 1],
        [0, 1, 0],
        [1, 0, 1],
        [0, 1, 0],
        [1, 0, 1]
    ])

    r = np.kron(pattern, M)

    ### END STUDENT CODE

    return r


def dot_product(v1:np.ndarray, v2:np.ndarray) -> float:
    """
        Dot product of v1 and v2.
    """
    ### STUDENT CODE
    # TODO: Implement this function.
    if (len(v1) != len(v2)):
        return 0

    r = 0
    for i in range(0, len(v1)):
        r += v1[i] * v2[i]

    ### END STUDENT CODE

    return r

def cross_product(v1:np.ndarray, v2:np.ndarray) -> np.ndarray:
    """
        Cross product of v1 and v2.
    """
    ### STUDENT CODE
    # TODO: Implement this function.
    if (len(v1) != 3 or len(v2) != 3):
        return 0

    r = np.zeros_like(v1)
    v1Copy = np.append(v1, v1)
    v2Copy = np.append(v2, v2)

    for i in range(1, len(r) + 1):
        r[i - 1] = (v1Copy[i] * v2Copy[i + 1]) - (v1Copy[i + 1] * v2Copy[i])

    ### END STUDENT CODE

    return r

def vector_X_matrix(v:np.ndarray, M:np.ndarray) -> np.ndarray:
    """
        Defines the vector-matrix multiplication v*M.
    """
    ### STUDENT CODE
    # TODO: Implement this function.
    if  v.ndim != 1 or M.shape[0] != v.shape[0]:
        return 0

    r = np.zeros(M.shape[1]) # M.shape[1] is count columns of M
    for i in range(len(r)):
        sum = 0
        for j in range(M.shape[0]):
            sum += v[j] * M[j, i]
        r[i] = sum

    ### END STUDENT CODE

    return r

def matrix_X_vector(M:np.ndarray, v:np.ndarray) -> np.ndarray:
    """
        Defines the matrix-vector multiplication M*v.
    """
    ### STUDENT CODE
    if  v.ndim != 1 or M.shape[1] != v.shape[0]:
        return 0
    
    r = np.zeros(M.shape[0]) # M.shape[0] is count rows of M
    for i in range(len(r)):
        sum = 0
        for j in range(M.shape[1]):
            sum += M[i, j] * v[j]
        r[i] = sum


    ### END STUDENT CODE

    return r

def matrix_X_matrix(M1:np.ndarray, M2:np.ndarray) -> np.ndarray:
    """
        Defines the matrix multiplication M1*M2.
    """
    ### STUDENT CODE
    # TODO: Implement this function.
    if (M1.shape[1] != M2.shape[0]): # M1 cols and M2 rows must be equal
        return 0
      
    r = np.zeros((M1.shape[0], M2.shape[1]))
    for i in range(r.shape[0]):
        for j in range(r.shape[1]):
            s = 0
            for k in range(M1.shape[1]):
                s += M1[i, k] * M2[k, j]
            r[i, j] = s
            
     ### END STUDENT CODE

    return r

def matrix_Xc_matrix(M1:np.ndarray, M2:np.ndarray) -> np.ndarray:
    """
        Defines the element-wise matrix multiplication M1*M2 (Hadamard Product).
    """
    ### STUDENT CODE
    # TODO: Implement this function.

    if M1.shape != M2.shape:
        return 0
    
    r = np.zeros(M1.shape)
    for i in range(r.shape[0]):
        for j in range(r.shape[1]):
            r[i, j] = M1[i, j] * M2[i, j]

    ### END STUDENT CODE
    

    return r

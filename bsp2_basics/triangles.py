from typing import List, Tuple

import numpy as np

def define_triangle() -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    ### STUDENT CODE
    # TODO: Implement this function.

    P1 = np.array([1 + 4, -1 * (1 + 1), -1 * (1 + 9)])
    P2 = np.array([-1 * (1 + 9), -1 * (1 + 2), 1 + 0])
    P3 = np.array([-1 * (1 + 1), 1 + 9, -1 * (1 + 2)])

    ### END STUDENT CODE

    return P1, P2, P3

def define_triangle_vertices(P1:np.ndarray, P2:np.ndarray, P3:np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    ### STUDENT CODE
    # TODO: Implement this function.

    P1P2 = P2 - P1
    P2P3 = P3 - P2
    P3P1 = P1 - P3
    ### END STUDENT CODE

    return P1P2, P2P3, P3P1

def compute_lengths(P1P2:np.ndarray, P2P3:np.ndarray, P3P1:np.ndarray) -> List[float]:
    ### STUDENT CODE
    # TODO: Implement this function.

    lengthP1P2 = np.sqrt(sum(x**2 for x in P1P2))
    lengthP2P3 = np.sqrt(sum(x**2 for x in P2P3))
    lengthP3P1 = np.sqrt(sum(x**2 for x in P3P1))

    norms = [lengthP1P2, lengthP2P3, lengthP3P1]

    ### END STUDENT CODE

    return norms

def compute_normal_vector(P1P2:np.ndarray, P2P3:np.ndarray, P3P1:np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    ### STUDENT CODE
    # TODO: Implement this function.

    n = np.cross(P1P2, P2P3)
    n_Length = np.linalg.norm(n)

    if (n_Length == 0):
        n_normalized = n
    else:
        n_normalized = n / n_Length

    ### END STUDENT CODE

    return n, n_normalized

def compute_triangle_area(n:np.ndarray) -> float:
    ### STUDENT CODE
    # TODO: Implement this function.

    # Die Fläche eines Vektors ist 1/2 * der Betrag von n
    # Die Richtung des Normalvektors hat keinen Einfluss, da immer der Betrag genommen wird
    area = np.linalg.norm(n) * 0.5

    ### END STUDENT CODE

    return area

def compute_angles(P1P2:np.ndarray,P2P3:np.ndarray,P3P1:np.ndarray) -> Tuple[float, float, float]:
    ### STUDENT CODE
    # TODO: Implement this function.

    alpha = np.degrees(np.arccos(np.dot(P1P2, -P3P1) / (np.linalg.norm(P1P2) * np.linalg.norm(P3P1))))
    beta = np.degrees(np.arccos(np.dot(-P1P2, P2P3) / (np.linalg.norm(P1P2) * np.linalg.norm(P2P3))))
    gamma = np.degrees(np.arccos(np.dot(-P2P3, P3P1) / (np.linalg.norm(P2P3) * np.linalg.norm(P3P1))))
      
    ### END STUDENT CODE

    return alpha, beta, gamma


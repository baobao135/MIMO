import numpy as np


def givenPara(a,b):
    r = np.sqrt(a**2+b**2)
    sine = -b/r
    cosine = a/r
    return cosine, sine

def qrDecomposition(H):
    rows, cols = H.shape
    if cols > rows:
        return "Error: More columns than rows."
    R = H.copy()
    Q = np.identity(rows)

    for j in range(cols):
        for i in range(j + 1, rows):
            c, s = givenPara(R[j, j], R[i, j])
            
            R[j], R[i] = c * R[j] - s * R[i], s * R[j] + c * R[i]
            Q[:,j], Q[:,i] = c * Q[:,j] - s * Q[:,i], s * Q[:,j] + c * Q[:,i]
                
    return Q, R


def back_substitution(H, y):
    n = H.shape[1]
    X = np.zeros((n, 1))
    Q, R = qrDecomposition(H)
    y_modified = Q.T @ y

    for i in range(n-1, -1, -1):
        if i+1 > n-1:
            X[i] = y_modified[i] / R[i, i]
        else:
            X[i] = (y_modified[i] - R[i, i+1:] @ X[i+1:]) / R[i, i]
    return X


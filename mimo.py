import numpy as np

def givenPara(a,b):
    r = np.sqrt(a**2+b**2)
    sine = -b/r
    cosine = a/r
    return cosine, sine

def givenMatrix(H):
    matrix = H.copy().astype(float)
    rows, cols = matrix.shape

    for j in range(cols):
        for i in range(j + 1, rows):
            if matrix[i, j] != 0:
                c, s = givenPara(matrix[j, j], matrix[i, j])
                row_j = matrix[j, :].copy()
                row_i = matrix[i, :].copy()
                
                matrix[j, :] = c * row_j - s * row_i
                matrix[i, :] = s * row_j + c * row_i

                matrix[i, j] = 0 
                
    return matrix







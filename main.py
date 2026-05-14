import mimo
import numpy as np

if __name__ == "__main__":
    H = np.array([[4.24264069, 9.19238816, 8.48528137],
                  [0.        , 2.12132034, 2.82842712],
                  [6.        , 8.        , 0.        ]])
    Y = np.array([[1], [2], [3]])
    
    q,r,x = mimo.test(H, Y)
    Q, R = np.round(mimo.qrDecomposition(H), 8)
    X = np.round(mimo.back_substitution(H, Y), 8)
    mimo.print_compare(Q, q, "Q (Custom)", "Q (Numpy)")
    mimo.print_compare(R, r, "R (Custom)", "R (Numpy)")
    mimo.print_compare(X, x, "X (Custom)", "X (Numpy)")
    
   
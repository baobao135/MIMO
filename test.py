import numpy as np

def test(H, y):
    Q, R = np.linalg.qr(H)
    X = np.linalg.solve(H, y)
    return Q, R, X

def print_compare(mat1, mat2, title1="Result", title2="Answer", width=40):
    lines1 = str(mat1).split('\n')
    lines2 = str(mat2).split('\n')
    
    print(f"{title1:<{width}} | {title2}")
    print("-" * (width * 2 + 3))
    
    max_lines = max(len(lines1), len(lines2))
    for i in range(max_lines):
        l1 = lines1[i] if i < len(lines1) else ""
        l2 = lines2[i] if i < len(lines2) else ""
        print(f"{l1:<{width}} | {l2}")
    print("\n")

def Swap(x, y):
    return y, x

# Sinov (A, B) va (D, C) juftliklari uchun
A, B, C, D = 1, 2, 3, 4
A, B = Swap(A, B)
D, C = Swap(D, C)
print(f"A={A}, B={B}, C={C}, D={D}")
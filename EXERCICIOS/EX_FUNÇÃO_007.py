# exercício de função

def somar(a=0, b=0, c=0):
    s = a + b + c
    return s

# Programa principal
r1 = somar(3, 2, 5)
r2 = somar(5, 7)
r3 = somar(3)
r_final = r1 + r2 + r3
print(f'Meus cálculos deram {r1}, {r2}, {r3} e a soma é {r_final}')
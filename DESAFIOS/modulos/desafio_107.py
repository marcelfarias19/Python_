# crie um módulo chamado moeda.py que tenha as funções incorporadas aumentar(), diminuir(), dobro(), metadde().
# faça tambem um programa que importe esse modulo e use algumas dessas funções.

# Programa principal
from ex_107 import moeda 

p = float(input('digite o preço: R$ '))
met = moeda.metade(p)
print(f'A metade de {p} é {met:.2f}')
print(f'O dobro de {p} é {moeda.dobro(p)}')
print(f'Aumentando 10%, temos {moeda.aumentar(p)}')
print(f'Reduzindo 13%, temos {moeda.reduzir(p)}')


# Adapte o código do desafio 107, criando uma função adicional chamado moeda(), quwe consiga mostrar os valores como um valor monetário formatado.

# Programa principal
from ex_108 import moeda

n = float(input('Digite o preço: ')) 
print(f'A metade de R${moeda.moeda(n)} é R${moeda.moeda(moeda.metade(n))}')
print(f'O dobro de R${moeda.moeda(n)} é {moeda.moeda(moeda.dobro(n))}')
print(f'Aumentando 10%, temos R${moeda.moeda(moeda.aumentar(n, 10))}')
print(f'Diminuindo 15%, temos R${moeda.moeda(moeda.reduzir(n, 15))}')


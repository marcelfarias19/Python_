# modifique as funções que foram criadas no desafio 107 para que elas aceitem um parametro a mais, informando se o valor retornado por eles vai ser ou não formatado pela função moeda() desenvolvida nmo desafio 108

from ex_109 import moeda

n = float(input('Digite o preço: ')) 
print(f'A metade de {moeda.moeda(n)} é {moeda.metade(n)}')
print(f'O dobro de {moeda.moeda(n)} é {moeda.dobro(n)}')
print(f'Aumentando 10%, temos {moeda.aumentar(n, 10)}')
print(f'Diminuindo 13%, temos {moeda.reduzir(n, 13)}')

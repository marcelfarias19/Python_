# crie um pacote chamado utilidadesCeV que tenha 2 módulos internos chamado de moeda e dados. / transfira todas as funções utilizadas no desejo107, 108 e 109 para o primeiro pacote e mamntenha tudo funcionando.

from ex_111.utilidadesCeV import moeda 

n = float(input('Digite o preço: ')) 
moeda.resumo(n, 80, 35)
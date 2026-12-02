# faça uma programa que tenha uma função chamada ficha(), que receba 2 parâmetros opcionais: nome de um jogador, e quantos gols ele marcou. o programa deverá ser capaz de mostrar a ficha do jogador mesmo que algum dado não tenha sido informado.

def ficha(n= str('<desconhecido>'), g=0): 
    """
    -> Ficha técnica
    :Param n: recebe o nome
    :param g: recebe o número de gols
    """
     
    if not n:
        n = '<desconhecido>'
    if not g:
        g = 0 
    else:
        g = int(g)       
    print(f'O jogador {n} fez {g}')    


#programa principal
print('-'*15)
jogador = str(input('Nome do jogador: '))
gols = input('Número de gol(s): ')
ficha(jogador, gols)

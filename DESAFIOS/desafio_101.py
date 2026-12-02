# Crie um programa que tenha uma função chamada voto() que vai receber como parâmetro o ano de nascimento de uma pessoa, retornando um valor literal indicando se uma pessoa tem um voto negado, opcional ou obrigatório nas eleições.

from datetime import date

def voto(ano):
    ano_atual = date.today().year
    v = ano_atual - ano
    if v >= 18 and v < 70:
        print(f'Com {v} anos: VOTO OBRIGATÓRIO')
    elif v >= 70:
        print(f'Com {v} anos: VOTO OPCIONAL')
    else:
        if v < 18:
            print(f'Com {v} anos: NÃO VOTA') 
            
    return v  

# programa principal
x = int(input('Em que ano você nasceu? '))
voto(x)

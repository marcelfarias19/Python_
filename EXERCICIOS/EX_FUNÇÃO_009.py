# criando um mini-sistema de ajuda no python
from time import sleep
c = ('\033[m',        # 0 - sem cores
     '\033[0;30;41m', # 1 - vermelho
     '\033[0;30;42m', # 2 - verde
     '\033[0;30;43m', # 3 - amarelo
     '\033[0;30;44m', # 4 - azul
     '\033[0;30;45m', # 5 - roxo
     '\033[7;30m'     # 6 - branco
);

def titulo(msg, cor=0):
    tam = len(msg)
    print(c[cor], end='')
    print('='* tam)
    print(msg)
    print('='* tam)
    sleep(1)
    print(c[0], end='')
    
def ajuda(com):
    print(c[6], end='')
    help(com) 
    sleep(1)
    print(c[0], end='')   
    
# Programa principal
comando = ' '
while True:
    titulo('>> SISTEMA DE CONSULTA PyTHON <<', 5)
    comando = str(input('Escreva função ou comando: ( FIM ENCERRA ) '))
    if comando.upper() == 'FIM':
        break
    else:
        ajuda(comando)
titulo('--PROGRAMA ENCERRADO--', 2)
# criando um mini-sistema de ajuda dentro do python.
from time import sleep

c = ('\033[m',
     '\033[0;30;41m',
     '\033[0;30;42m',
     '\033[0;30;43m',
     '\033[0;30;44m',
     '\033[0;30;45m',
     '\033[7;30m'      
);

def titulo(msg, cor=0):
    tam = len(msg) + 4 
    print(c[cor], end='')
    print('='* tam)
    print(f'  {msg}')
    print('='* tam)
    print(c[0], end='')
    sleep(0.6)

def ajuda(com):    
    print(f'Acessando o manual de comando \'{com} \'', 4)
    print(c[6], end='')
    help(com) 
    print(c[0], end='')
    sleep(0.6)    

comando = ''    
while True:
    titulo(' >> SISTEMA DE CONSULTA PYTHON <<', 2)
    comando = str(input('escreva uma função ou um comando: (FIM - encerra)  '))
    if comando.upper() == 'FIM':
        break
    else:
        ajuda(comando)
titulo('--PROGRAMA ENCERRADO--', 1)
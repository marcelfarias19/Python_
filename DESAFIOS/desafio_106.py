# faça um mini-sistema que utilize o interactive-help do python. O usuário vai digitar o comando e o manual vai aparecer, quando o usuário digitar a palavra "fim", O programa se encerrerá. obs: use cores.
c = ('\033[m',
     '\033[0;30;41m',     
     );

def ajuda(com):
    help(com)    

def titulo(msg, cor=0):
    tam = len(msg) + 4   
    print(c[cor], end='') 
    print('~'* tam)
    print(f'  {msg}')
    print('~'* tam)
    print(c[0], end='')

#Programa principal    
comando = ''
while True:
    titulo('SISTEMA DE AJUDA PyHELP', 1)
    comando = str(input('Função ou biblioteca > '))
    if comando.upper() == 'FIM':
        break
    else:
        ajuda(comando)
titulo('ATÉ LOGO', 1)
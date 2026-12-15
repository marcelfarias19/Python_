# Reescreva a função leiaint() do desafio 104, incluindo agora a possibilidade da digitação de um número de tipo inválido, aprobveite e crie um função leiaFloat() com a mesma funcionalidade.

def leiaInt(msg):
    while True:
        try: 
            n = int(input(msg))
        except(ValueError, TypeError):
            print('\033[0;30;41mERROR! por favor, digite um número inteiro válido\033[m')
            continue
        except (KeyboardInterrupt):
            print('entrada de dados interrompida pelo usuário') 
            return 0   
        else:
            return n

def leiaFloat(msg):
    while True:
        try:
            n = float(input(msg))
        except (ValueError, TypeError):
            print('\033[0;30;41mERROR! por favor, Digite um número real válido: \033[m')
            continue
        except (KeyboardInterrupt):
            print('\033[0;31mEntrada de dados interrompidas pelo usuário\033[m')
            return 0
        else:
            return n
            
n1 = leiaInt('digite um valor inteiro: ')
n2 = leiaFloat('digite um valor real: ')
print(f'O valor inteiro digitado foi {n1} e o real foi {n2} ')
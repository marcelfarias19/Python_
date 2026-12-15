# Reescreva a função leiaint() do desafio 104, incluindo agora a possibilidade da digitação de um número de tipo inválido, aprobveite e crie um função leiaFloat() com a mesma funcionalidade.
def leiaInt(msg):
    valido = False
    while not valido:
        entrada = str(input(msg))
        if entrada.isalpha() or entrada.isspace():
            print(f'\033[0;033;41mERROR!\" {entrada} \" por favor, digite um número inteiro válido: \033[m')
        elif entrada == '':                
                print('\033[0;31mUsuário preferiu não digitar esse número\033[m ')
                return 0
        else:
            valido = True
            return int(entrada)            

def leiaFloat(msg):
    valido = False
    while not valido:
        entrada = str(input(msg)).replace(',', '.')
        if entrada.isalpha() or entrada.isspace():
            print(f'\033[0;33;41mERROr!\" {entrada} \" por favor, digite um número real válido: \033[m')
        elif entrada == '':            
            print('\033[0;31mUsuário preferiu não digitar esse número\033[m')
            return 0                
        else:
            valido = True
            return float(entrada)
        
# programa principal    
n = leiaInt('Digite um valor inteiro: ')
p = leiaFloat('digite um valor real: ')
print('Usuário preferiu não digitar esse número')
print(f'O valor inteiro digitado foi {n} e o valor real foi {p}')

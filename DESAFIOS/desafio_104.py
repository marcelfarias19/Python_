# crie um programa que tenha a função leiaInt() , que vai funcionar de forma semelhante a função input() do python , só que fazendo a validação para ceitar apenas um valor numérico.

def leiaInt(msg):
    ok = False
    valor = 0
    while True:
        n = str(input(msg))
        if n.isnumeric():
            valor = int(n)
            ok = True
        else:
            print('\033[0;31mERRO! digite um número inteiro válido. \033[m')
        if ok:
            break
    return valor
  
# programa principal  
n = leiaInt('Digite um valor: ')
print(n)
print(f'Você acabou de digitar o número {n}')
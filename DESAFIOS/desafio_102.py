# Crie um programa que tenha a função fatorial() que receba 2 parâmetros, o primeiro que indique o número a calcular e o segundo chamado show, que será um valor lógico opcional, indicando se será mostrado ou não na tela o processo de cálculo do fatorial.

def fatorial(num = 1):
    f = 1
    for c in range(num, 0, -1):
        f *= c
        return f
    
# Programa principal

# Crie um programa que tenha a função fatorial() que receba 2 parâmetros, o primeiro que indique o número a calcular e o segundo chamado show, que será um valor lógico opcional, indicando se será mostrado ou não na tela o processo de cálculo do fatorial.

def fatorial(n, show=False):
    """
    -> Calcula o fatorial de um número
    :parama n: O número a ser calculado
    :param show: (opcional) mostrar ou não a conta
    :return: retorna o valor do fatorial de um número
    """
    f = 1
    for c in range(n, 0, -1):
        if show:
            print(c, end=' ')
            if c > 1:
                print(' x ', end=' ')
            else:
                print(' = ', end=' ')
        f *= c
    return f
    
# Programa principal
print(fatorial(5, show=True))

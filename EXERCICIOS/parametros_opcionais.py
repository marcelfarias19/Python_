# parâmetros opcionais

def somar(a=0, b=0, c=0):
    """
    -> Faz a soma de três valores e mostra o resultado na tela
    :param a: O primeiro valor.
    :param b: O segundo valor.
    :param C: O terceiro valor
    Função criada por Marcel farias
    """
    s = a + b + c
    print(f'a soma vale {s}')

# Programa principal

somar(3, 2, 5)
somar(8, 4)
somar()


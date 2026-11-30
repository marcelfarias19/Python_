# docstring , é praticamente uma string de documentação.
# ele cria uma documentação para as funções que você criar.
# Para criar você abre aspas duplas 3 vezes em baixo do def

def contador(i, f, p):
    """ 
    -> faz uma contagem e mostra na tela.
    :param i: ínicio da contagem 
    :param f: Fim da contagem
    :param p: Passo da contagem
    :return: sem retorno   
    """
    c = i
    while c <= f:
        print(f'{c}', end='..')
        c+= p
    print('FIM')
   
contador(2, 10, 2)

help(contador)
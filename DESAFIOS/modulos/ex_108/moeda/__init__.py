# criar as funções

def metade(num = 0):
    m = num / 2
    return m 

def dobro(num = 0):
    m = num * 2
    return m

def aumentar(preço=0, taxa=0):
    res = preço + (preço * taxa/100)
    return res

def reduzir(preço=0, taxa=0):
    res = preço - (preço * taxa/100) 
    return res

def moeda(preço=0, moeda= 'R$'):
       
    return f'{moeda}{preço:.2f}'.replace('.', ',')
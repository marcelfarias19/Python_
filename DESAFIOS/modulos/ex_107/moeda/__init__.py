# criar as funções

def metade(num):
    m = num / 2
    return m 

def dobro(num):
    m = num * 2
    return m

def aumentar(preço = 0, taxa = 0):
    res = preço + (preço * taxa/100)
    return res

def reduzir(preço=0, taxa=0):
    res = preço - (preço * taxa/100) 
    return res
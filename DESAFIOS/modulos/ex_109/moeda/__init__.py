# criar as funções

def metade(preço = 0, moeda='R$', format=False):
    m = preço / 2       
    return f'{moeda}{m:.2f}'.replace('.', ',') if format == True else preço  
    
def dobro(preço=0, moeda='R$', format=True):    
    m = preço * 2
    return f'{moeda}{m:.2f}'.replace('.', ',') if format == True else preço

def aumentar(preço=0, taxa=0, moeda='R$', format=True):
    res = preço + (preço * taxa/100)
    return f'{moeda}{res:.2f}'.replace('.', ',') if format == True else preço

def reduzir(preço=0, taxa=0, moeda='R$', format=True):
    res = preço - (preço * taxa/100) 
    return f'{moeda}{res:.2f}'.replace('.', ',') if format == True else preço

def moeda(preço=0, moeda= 'R$'):       
    return f'{moeda}{preço:.2f}'.replace('.', ',')
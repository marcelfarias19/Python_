# criar as funções

def metade(num = 0, moeda='R$', show=True):
    if show:    
        m = num / 2       
        return f'{moeda}{m:.2f}'.replace('.', ',')   
    
def dobro(num=0, moeda='R$', show=True):    
    if show:
        m = num * 2
        return f'{moeda}{m:.2f}'.replace('.', ',')

def aumentar(preço=0, taxa=0, moeda='R$', show=True):
    if show:
        res = preço + (preço * taxa/100)
        return f'{moeda}{res:.2f}'.replace('.', ',')  

def reduzir(preço=0, taxa=0, moeda='R$', show=True):
    if show:
        res = preço - (preço * taxa/100) 
        return f'{moeda}{res:.2f}'.replace('.', ',')

def moeda(preço=0, moeda= 'R$'):       
    return f'{moeda}{preço:.2f}'.replace('.', ',')
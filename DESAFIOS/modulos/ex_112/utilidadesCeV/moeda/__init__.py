# criar as funções
def metade(preço = 0, moeda='R$'):
    m = preço / 2       
    return m 
    
def dobro(preço=0, moeda='R$'):    
    m = preço * 2
    return m

def aumentar(preço=0, taxa=0, moeda='R$'):
    res = preço + (preço * taxa/100)
    return res

def reduzir(preço=0, taxa=0, moeda='R$'):
    res = preço - (preço * taxa/100) 
    return res

def moeda(preço=0, moeda= 'R$'):       
    return f'{moeda}{preço:.2f}'.replace('.', ',')

def resumo(preço=0, aum=0, red=0 , moeda='R$'):
    print('-='*20)
    print('RESUMO DO VALOR'.center(40))    
    print('-='*20)     
    print(f'{"Preço analisando: ":<20} {moeda}{(preço):.2f}'.replace('.', ','))
    print(f'{"Metade do preço: ":<20} {moeda}{metade(preço):.2f}'.replace('.', ','))
    print(f'{"Dobro do preço: ":<20} {moeda}{dobro(preço):.2f}'.replace('.', ','))
    print(f'{aum}{"% de aumento: ":<18} {moeda}{aumentar(preço, aum):.2f}'.replace('.', ','))
    print(f'{red}{"% de redução: ":<18} {moeda}{reduzir(preço, red):.2f}'.replace('.', ','))
    print('-='*20)
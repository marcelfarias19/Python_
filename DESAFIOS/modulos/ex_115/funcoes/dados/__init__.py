# dados 
from time import sleep

def cadastro():    
    print('-='*20)
    print('-- NOVO CADASTRO --'.center(40))    
    print('-='*20)
    dados = {}    
    dados['nome'] = str(input('Nome: '))
    dados['idade'] = int(input('Idade: '))
    
    with open('pessoas.txt', 'a', encoding='utf-8') as arquivo:
        arquivo.write(f'{dados["nome"]};{dados["idade"]}\n')
    
    sleep(0.7)
    print(f'Registro de {dados["nome"]} adicionado')
    return dados

pessoas = []
        
def lista():
    print('-='*20)
    print('-- PESSOAS CADASTRADAS --'.center(40))
    print('-='*20)
    for i, v in enumerate(pessoas):
        for k, v in v.items():
            print(f'{k} {v:<25}', end=' ')
        print()
    
    
    

    
    
    
        
    
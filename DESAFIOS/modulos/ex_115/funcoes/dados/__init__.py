# dados 
from time import sleep

def cadastro():
    sleep(0.8)
    try:    
        print('-='*30)
        print('-- NOVO CADASTRO --'.center(60))    
        print('-='*30)
        dados = {}    
        dados['nome'] = str(input('\033[0;33mNome: \033[m'))                    
        dados['idade'] = int(input('\033[0;33mIdade: \033[m'))  
        
    except(KeyError, NameError, TypeError):
        print('ERROR: por favor digite dados válidos')
        return    
    
    with open('pessoas.txt', 'a', encoding='utf-8') as arquivo:
        arquivo.write(f'{dados["nome"]};{dados["idade"]}\n')
    
    sleep(0.7)
    print(f'\033[0;32mRegistro de {dados["nome"]} adicionado\033[m')
    return dados

def deletar():
    try:
        print('-='*30)
        print('-- APAGAR ARQUIVOS --'.center(60))    
        print('-='*30)
        nome = str(input('Nome: '))        
        idade = int(input('Idade: ')) 
        for pessoa in pessoas: 
            if pessoa['nome'] == nome and pessoa['idade'] == idade:
                pessoas.remove(pessoa)
                print('\033[0;32mCadastro excluído\033[m')
                
                with open('pessoas.txt', 'w', encoding='utf-8') as arquivo:
                    for pessoa in pessoas:
                        arquivo.write(f'{pessoa["nome"]};{pessoa["idade"]}\n')
                
                return
                
    except(TypeError, ValueError):
        print('\033[0;30;41mERROR: por favor digite dados válidos\033[m')
        return
    
pessoas = []
        
def lista():
    sleep(0.8)
    print('-='*30)
    print('-- PESSOAS CADASTRADAS --'.center(60))
    print('-='*30)
    for i, v in enumerate(pessoas):
        for k, v in v.items():
            print(f'{k} {v:<44}', end=' ')
        print()
    
    
    

    
    
    
        
    
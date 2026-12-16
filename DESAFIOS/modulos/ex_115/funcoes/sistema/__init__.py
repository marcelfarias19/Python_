from time import sleep
from ex_115.funcoes import dados

def carregar():
    try:
        with open('pessoas.txt', 'r', encoding='utf-8') as arquivo:
            for linha in arquivo:
                nome, idade = linha.strip().split(';')
                dados.pessoas.append({
                    'nome': nome,
                    'idade': int(idade)
                })
    except FileNotFoundError:
        pass

def menuPrincipal():
    opcao = 0    
    while True:
        print('-='*20)
        print(' MENU PRINCIPAL'.center(40))
        print('-='*20)
        print('1 - ver pessoas cadastradas')
        print('2 - Cadastrar nova pessoa')
        print('3 - Sair do sistema')
        print('-='*20)        
        opcao = int(input('Sua opção: ')) # Fazer tratamento de dados             
        
        if opcao == 1:
            dados.lista() 
          
        if opcao == 2:
            dados.pessoas.append(dados.cadastro())
        
        if opcao == 3:  
            sleep(0.8)         
            print('Saindo do sistema... Até logo!')
            break  
         
carregar()      

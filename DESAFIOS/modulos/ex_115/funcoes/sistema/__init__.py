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
    sleep(0.8)
    opcao = 0    
    while True:
        try:
            print('-='*20)
            print('-- MENU PRINCIPAL --'.center(40))
            print('-='*20)
            print('\033[0;33m1 -\033[m \033[0;34mver pessoas cadastradas\033[m')
            print('\033[0;33m2 -\033[m \033[0;34mCadastrar nova pessoa\033[m')
            print('\033[0;33m3 -\033[m \033[0;34mDeletar pessoas\033[m')
            print('\033[0;33m4 -\033[m \033[0;34mSair do sistema\033[m')
            print('-='*20)        
            opcao = int(input('\033[0;33mSua opção: \033[m')) # Fazer tratamento de dados             
            
            if opcao == 1:
                dados.lista() 
            
            if opcao == 2:                
                dados.pessoas.append(dados.cadastro())          
            
            if opcao == 3:
                dados.deletar()    
                
            if opcao == 4:  
                sleep(0.8)         
                print('\033[0;33mSaindo do sistema... Até logo!\033[m')
                break 
            
            if opcao >= 5:
                print('\033[0;30;41mERROR! por favor, digite uma opção válida\033[m')  
            
        except(TypeError, ValueError, KeyError ):
            print('\033[0;30;41mERROR! por favor, digite uma opção válida\033[m')
        
         
carregar()  
   

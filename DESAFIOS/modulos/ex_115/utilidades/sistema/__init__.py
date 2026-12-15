

def menuPrincipal():
    opcao = 0
    dados = {} 
    cadastro = [] 
    while True:
        print('-='*20)
        print(' MENU PRINCIPAL'.center(40))
        print('-='*20)
        print('1 - ver pessoas cadastradas')
        print('2 - Cadastrar nova pessoa')
        print('3 - Sair do sistema')
        print('-='*20)        
        opcao = int(input('Sua opção: '))
        
        print('-='*20)     
        if opcao == 1:
            dados['nome'] = str(input('nome: '))
            dados['idade'] = int(input('idade: '))
            cadastro.append(dados.copy())
            dados.clear()
            
        if opcao == 2:
           for i, n in enumerate(cadastro):
               for k, v in n.items():
                   print(f'{k} {v}', end=' ') 
               print()  
        
        if opcao == 3:           
            print('Saindo do sistema... Até logo!')
            break   
        
menuPrincipal()
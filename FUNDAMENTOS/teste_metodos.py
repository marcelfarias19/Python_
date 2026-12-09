# teste de metódos como max() ou min()

c = ('\033[M',
     '\033[0;30;42'    
);

def titulo(msg, cor=0):
    tam = len(msg) + 4
    print(c[cor], end='')
    print('='* tam)
    print(f'  {msg}')
    print('='* tam)
    print(c[0], end='')

dados = {}
resp = 'N'
lista = []
m_novo = 0
m_velho = 0
media_idade = 0
cont = 1
soma_idade = 0
quantidade = 0
mulheres_cadastro = []
acima_media = []

# Programa principal
while True:
    titulo('>> CADASTRO DE PESSOAS <<')
    dados['nome'] = str(input('Digite o nome do jogador: '))
    dados['idade'] = int(input('idade: '))
    
    while True:
        dados['sexo'] = str(input('sexo: [M/F] ')).upper().strip()
        if dados['sexo'] in 'MF':
            break
        else:
            print('\033[0;30;42mERROR! digite apenas M ou F: \033[m') 
            
    if dados['idade'] > m_velho:
        m_velho = dados['idade'] 
    if cont == 1:
        m_novo = dados['idade']
    if dados['idade'] < m_novo:
        m_novo = dados['idade']  
    cont += 1
    
    quantidade += 1    
    soma_idade += dados['idade']     
    media_idade = soma_idade / quantidade
    
    lista.append(dados.copy())   
     
    for v in dados.values():
        if v == 'F':
            mulheres_cadastro.append(dados['nome'])   
    
    while True:
        resp = str(input('deseja continuar: [S/N] ')).upper().strip()
        if resp in 'SN':
            break
        else:
            print('\033[0;30;42mERROR! digite apenas S ou N: \033[m')    
    if resp == 'N':
        break
# Fazer uma lista com as pessoas que foram inscritas
# acrescentar nomes das mulheres cadastradas
titulo('-- RESULTADOS --') 
print('COD: NOME:     IDADE:    SEXO:')
for i, v in enumerate(lista):
    print(f'{i:<4} {v["nome"]:<10} {v["idade"]:<9} {v["sexo"]}')
print('-='*15)
    
print(f'as mulheres cadastradas foram: ', end=' ')
for pessoa in mulheres_cadastro:
    print(f'{pessoa}', end=' ')
print()
print(f'A idade do mais velho: {m_velho}')
print(f'A idade do mais novo : {m_novo}')
print(f'A média das idades: {media_idade:.2f}')
print('-'* 20)
print('O nome das pessoas acima da média: ')
for pessoa in lista:
    if pessoa['idade'] > media_idade:
        acima_media.append(pessoa)
for p in acima_media:
    for k, v in p.items():
        print(f'{k} {v} , ', end=' ')
    print()
print()
titulo('--PROGRAMA ENCERRADO--')

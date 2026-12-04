# faça um programa que tenha uma função chamada notas(), que pode receber várias notas de alunos e vai retornar um dicionário com as seguintes informações.
# quantidade de notas / a maior nota / a menor nota / a média da turma / a situação opcional

def notas(*num, sit=False):  
    """
    -> função para analisar notas e situações de vários alunos.
    :Param num: uma ou mais notas dos alunos (aceira várias)
    :Param sit: valor opcional, indicando se deve ou não adicionar a situação
    :Return: dicionário com várias informações sobre a situação da turma
    """       
    numeros = {}    
    numeros['total'] = len(num)        
    maior = num[0]   
    menor = num[0] 
    numeros['maior'] = maior  # aqui eu registrei os valores de maior e menor fora do laço For.
    numeros['menor'] = menor 
    for cont in num:
        if cont > maior:
            maior = cont            
        if cont < menor: 
            menor = cont             
    soma_n = sum(num)
    quant_num = len(num)
    numeros['media'] = soma_n / quant_num 
    if sit:
        if numeros['media'] >= 7:
            numeros['situação'] = 'Boa'        
        elif numeros['media'] > 6 and numeros['media'] < 7:
            numeros['situação'] = 'Razoável'  
        else:
            if numeros['media'] <= 6:
                numeros['situação'] = 'ruim'
    return numeros 

#programa principal
resp = notas(10, 3.5, 10, 6.5, sit=True)
print(resp)

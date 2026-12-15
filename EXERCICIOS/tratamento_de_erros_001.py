# tratamentos
try:
    a = int(input('numerador: '))
    b = int(input('Denominador: '))
    r = a / b    
except Exception as erro:
    print(f'Infelizmente tivemos um problema {erro.__class__})')
else:    
    print(f'O resultado é {r:.2f}')
finally:
    print('Volte sempre! Muito Obrigado!') 
    
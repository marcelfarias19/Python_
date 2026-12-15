# crie um código em python que teste se o site está acessivel pelo computador usado.

import requests

site = 'https://pudim.com.br/'

try:
    resposta = requests.get(site, timeout=10)
    if resposta.status_code == 200:
        print('\033[0;32mSite está acessível\033[m')
    else:
        print(f'Site respondeu, mas retornou status {resposta.status_code}')
        
except requests.exceptions.ConnectionError:
    print('\033[;0;30;41mNão foi possivel acessar o site\033[m')
    
except:
    print('\033[0;30;41o site demorou de mais para responder\033[m')
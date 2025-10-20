from fastapi import FastAPI, Query
import requests


#Criando primeiro endpoint
app = FastAPI()

@app.get('/api/hello')
def hello_world():
    '''
    Endpoint que exibe uma mensagem incrivel para gordos sebosos
    '''
    return {'Hello': 'World'}

@app.get('/api/restaurantes/')
def get_restaurantes(restaurante: str = Query(None)):
    '''
    Endpoint para visualizar os cardapios dos restaurantes
    '''
    url = 'https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json'

    response = requests.get(url)

    if response.status_code == 200:
        dados_em_jason = response.json()

        if restaurante is None:
            return {'Dados': dados_em_jason}
        dados_restaurante = []
        for item in dados_em_jason:
            if item['Company'] == restaurante:
                dados_restaurante.append({
                    'Item': item['Item'],
                    'Preço': item['price'],
                    'Descricao': item['description']
                })
        return {'Restaurante': restaurante, 'Cardapio': dados_restaurante}
    else:
        return {'Erro':f"{response.status_code}  -  {response.text}"}
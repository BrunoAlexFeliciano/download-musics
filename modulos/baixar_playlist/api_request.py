from yt_dlp import YoutubeDL 
import requests
import json
import os

def add_dados():
    api_key = input("cole sua api key:")
    playlistId = input("cole a ID da playlist:")
    return api_key, playlistId

def fazer_requisicao(api_key=api_key, playlistId=playlistId):

    endpoin = "https://www.googleapis.com/youtube/v3/playlistItems"
    pagetoken = None
    all_dados = []

    while True:
        params = {
                "part": "snippet",
                "playlistId": playlistId,
                "maxResults": 50,
                "key": api_key
                }
        try:
            if pagetoken:
                params["pageToken"] = pagetoken

            resposta = requests.get(endpoin, params=params)
            resposta.raise_for_status()

            dados = resposta.json()
            all_dados.extend(dados["items"])

            pagetoken = dados.get("nextPageToken")
            
            if not pagetoken:
                print("nao ha mais videos a serem requisitados, add videos a playlist e tente novamete")
                break
            return all_dados
        
        except requests.exceptions.RequestException as erro:
            print("Erro:", erro)

def salvar_json(dados=dados, pasta="dados", nome="playlist.json"):
    os.makedirs(pasta, exist_ok=True)
    caminho = os.path.join(pasta, nome)

    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, indent=4, ensure_ascii=False)

    return caminho

def baixar(arquivo_json=caminho):
    with open(arquivo_json, "r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)
        


def baixar_playlist():
    api_key, playlistId = add_dados()
    dados = fazer_requisicao(api_key, playlistId)
    caminho = salvar_json(dados)
    baixar(caminho)

























from pathlib import Path
from yt_dlp import YoutubeDL
import requests
import json
#import sys

def add_dados():
    api_key = input("cole sua api key:")
    playlistId = input("cole a ID da playlist:")
    return api_key, playlistId

def fazer_requisicao(api_key, playlistId):

    endpoin = "https://www.googleapis.com/youtube/v3/playlistItems"
    pagetoken = None 
    all_dados = []

    try:
        params = {
                "part": "snippet",
                "playlistId": playlistId,
                "maxResults": 50,
                "key": api_key
                }

        while True:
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
        return[]

def salvar_json(dados):
    
    root = Path(__file__).resolve().parents[2] #como esta sendo usado o pathlib
    json_path = root / "data" / "json" / "playlist.json"

    json_path.parent.mkdir(parents=True, exist_ok=True)

    with open(json_path, "w", encoding="utf-8") as arquivo: #revisar with
        json.dump(dados, arquivo, indent=4, ensure_ascii=False)

    return json_path

def filtrar_json(arquivo_json, titulo_Id=[], add_titulo_Id={}):
    with open(arquivo_json, "r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)
                
        for dado in dados:
           titulo = dado["snippet"]["title"]
           Id_video = dado["snippet"]["resourceId"]["videoId"]

           add_titulo_Id["titulo"] = titulo
           add_titulo_Id["id_video"] = Id_video
           titulo_Id.append(add_titulo_Id)
           add_titulo_Id = {}

    return titulo_Id

def baixar_playlist(ydl_opts):
    api_key, playlistId = add_dados()
    dados = fazer_requisicao(api_key, playlistId)
    caminho = salvar_json(dados)
    titulos_id = filtrar_json(caminho)
    
    for video in titulos_id:
        print(f"baixando {video["titulo"]}")
        
        with YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(f"https://www.youtube.com/watch?v={video["id_video"]}", download=False)
            titulo = info.get("title")
            print(f"baixando {titulo}")
            ydl.download([f"https://www.youtube.com/watch?v={video["id_video"]}"])
























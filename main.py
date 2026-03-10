import sys
import questionary
from modulos.baixar_playlist import api_request
from modulos.baixar_musica import baixar_musica

funcoes = {
        "baixar musica": baixar_musica.baixar_musica,
        "baixar playlist": api_request.baixar_playlist,
        "sair":sys.exit
        }

ydl_opts = {
    'format': 'bestaudio/best',
    'outtmpl': 'data/musicas/%(title)s.%(ext)s',
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '192',
    }],
}

def executar(opcao):
    funcao = funcoes.get(opcao)
    if funcao:
     funcao(ydl_opts) if opcao != "sair" else funcao()

while True:
    opcao = questionary.select(
	    'music player',
	    choices=[
		    'baixar musica',
		    'baixar playlist',
		    'sair'
		    ]
    ).ask()

    executar(opcao)

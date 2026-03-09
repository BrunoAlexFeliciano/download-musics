import questionary
from modulos.baixar_playlist import api_request

funcoes = {
        "baxar musica": ,
        "baixar playlist": api_request.baixar_playlist,
        "sair":
        }

opcao = questionary.select(
	'music player',
	choices=[
		'baixar musica',
		'baixar_playlist',
		'sair'
		]
).ask()

print('voce escolheu', opcao)


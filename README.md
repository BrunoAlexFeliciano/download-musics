# Music Player (TUI)

Um baixador de músicas para terminal feito em Python que permite baixar músicas individuais ou playlists do YouTube.

O programa utiliza uma TUI (Text User Interface) simples com três opções principais para facilitar o uso direto pelo terminal.

---

## Funcionalidades

### 1 - Baixar música

Permite baixar uma música específica do YouTube.

O programa solicita:
- O ID do vídeo do YouTube

A música é então:
- Convertida para MP3
- Salva em:
music_player/data/musicas

---

### 2 - Baixar playlist

Permite baixar todas as músicas de uma playlist do YouTube.

Para isso o usuário precisa:

1. Criar uma API Key no Google Cloud
2. Ativar a YouTube Data API v3
3. Criar uma playlist pública no YouTube
4. Copiar o ID da playlist

O programa irá solicitar:

- API_KEY
- Playlist ID

Funcionalidades adicionais:

- Baixa automaticamente todas as músicas da playlist
- Evita baixar músicas repetidas da mesma playlist
- Salva o JSON da playlist para controle dos downloads

Arquivos gerados:
music_player/data/musicas -> músicas baixadas
music_player/data/json -> dados da playlist em JSON

---

## Objetivo do projeto

Este projeto foi criado para:

- praticar Python
- trabalhar com APIs (YouTube Data API v3)
- manipulação de JSON
- organização de módulos Python
- criação de interfaces de terminal (TUI)

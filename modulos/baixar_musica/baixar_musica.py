from yt_dlp import YoutubeDL

def pedir_id():
    Id = input("cole o Id aqui:")

    return Id

def baixar_musica(ydl_opts):
    id = pedir_id()
    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(f"https://www.youtube.com/watch?v={id}", download=False)
        titulo = info.get("title")
        print(f"baixando {titulo}")
        ydl.download([f"https://www.youtube.com/watch?v={id}"])


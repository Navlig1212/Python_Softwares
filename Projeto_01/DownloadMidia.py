import yt_dlp as yt
import os

#Inicio
# Caminho base (funciona no .py e no .exe)
base = os.path.dirname(os.path.abspath(__file__))
caminho_ffmpeg = os.path.join(base, 'ffmpeg', 'bin')

# --- Perguntar se quer Playlist ou nao ---
while True:
    opc = input('Você quer baixar a playlist completa? [s/n]: ').lower()
    if opc in ['s', 'n']:
        break
    print("Resposta inválida! Digite 's' para sim ou 'n' para não.")

# --- Perguntar se quer vídeo ou áudio ---
while True:
    secopc = input('Você quer baixar Vídeo(v) ou Música(m)? ').lower()
    if secopc in ['v', 'm']:
        break
    print("Resposta inválida! Digite 'v' para vídeo ou 'm' para música.")

# --- Configurar pasta de saída ---
if secopc == 'v':
    pasta_saida = os.path.expandvars('%USERPROFILE%/Videos')
else:
    pasta_saida = os.path.expandvars('%USERPROFILE%/Music')

if opc == 's':
    out = os.path.join(pasta_saida, '%(playlist_index)s - %(uploader)s - %(title)s.%(ext)s')
else:
    out = os.path.join(pasta_saida, '%(uploader)s - %(title)s.%(ext)s')

# --- Formato e pós-processamento ---


if secopc == 'v':
    formato = 'bv*+ba/b'
    merge = 'mp4'
    key = {
        'key': 'FFmpegVideoConvertor',
        'preferedformat': 'mp4'
    }
else:
    formato = 'ba/b'
    merge = None
    key = {
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '192'
    }


# --- Núcleo yt-dlp ---
opcoes = {
    'format': formato,
    'ffmpeg_location': caminho_ffmpeg,
    'noplaylist': opc != 's',
    'outtmpl': out,

    'extractor_args': {
        'youtube': {
            'player_client': ['android']
        }
    },

    'postprocessors': (
        [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192'
        }] if secopc == 'm' else []
    )
}

if merge:
    opcoes['merge_output_format'] = merge


# --- Execução ---
try:
    url = input('Cole o link do vídeo ou playlist: ')

    with yt.YoutubeDL(opcoes) as ydl:
        resultado = ydl.download([url])

    if resultado == 0:
        input('Download concluído com sucesso! Aperte Enter para sair')
    else:
        input('Falha ao baixar: este vídeo não disponibiliza mídia de áudio/vídeo.')

except PermissionError as pe:
    input(f'ERRO!! {pe}. Verifique permissão nas pastas Vídeos/Músicas.')
except MemoryError as m:
    input(f'ERRO!! {m}. Playlist grande demais.')
except Exception as e:
    input(f'ERRO!! {e} — Reporte esse erro ao dev.')
    
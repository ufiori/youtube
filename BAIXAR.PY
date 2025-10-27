from pytubefix import YouTube
import instaloader
import os
import re

def Youtube(link):
    youtubeObject = YouTube(link)
    youtubeObject = youtubeObject.streams.get_highest_resolution()
    try:
        youtubeObject.download()
    except:
        print("Ocorreu um erro")
    print("Download realizado com sucesso")
    
def Instagram(link):
    try:
        instancia = instaloader.Instaloader()
        username = "netoufiori"
        session_file = f"{username}.session"

        if not os.path.exists(session_file):
            print("Tentando login interativo. Por favor, insira suas credenciais.")
            instancia.interactive_login(username)
            instancia.save_session_to_file(username) 
            print(f"Sessão salva em '{session_file}'.")
        else:
            print("Carregando sessão salva...")
            instancia.load_session_from_file(username, session_file)
        
        print(f"Baixando post: {link}")
        
        match = re.search(r'/(?:p|reel)/([A-Za-z0-9_-]+)', link)
        if not match:
            print("Erro: Não foi possível extrair o identificador (shortcode/reel) da URL.")
            return

        shortcode = match.group(1)
        
        post = instaloader.Post.from_shortcode(instancia.context, shortcode)
        
        instancia.download_post(post, target="#")
        print("Download realizado com sucesso")
        
    except Exception as e:
        print(f"Ocorreu um erro: {e}")


escolha = int(input("Baixar Youtube - 1 ou Instagram - 2  : "))


if escolha == 1:
    link = input("Cole aqui o link do vídeo do YouTube: ")
    Youtube(link)
else:
    link = input("Cole aqui o link do Post do Instagram: ")
    Instagram(link)
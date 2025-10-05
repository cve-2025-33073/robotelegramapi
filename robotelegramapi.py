# author: Ricardo - itanhaem@live.com

import requests
import sys

# Substitua abaixo o codigo pelo código do seu BOT no Telegram:
APIKEY = "1814387175:AAFegaS5B8Hb5kMVdTZ8xScq-o39XqRr4EU"
modo = ""
texto = ""

def primeiraMensagem():
    print("\n\nMemesoft(R) RoboTelegramAPI NT(TM)\n(C) Copyleft 1985-1993 Memesoft Corp.\n\n")

def prompt(modo):
    aviso=""
    comando=""
    if(modo == ""):
       aviso="C:\\>"
    if(modo == "e"):
       aviso="E:\\>"
    if(modo == "s"):
       aviso="S:\\>"   
    comando = input(aviso)
    return comando

def getNomeRobo(apiKey):
    if(apiKey == ""):
       return "null"
    ENDPOINT = f"https://api.telegram.org/bot{apiKey}/getMe"
    resposta = requests.get(ENDPOINT)
    resposta.raise_for_status() 
    dados = resposta.json() 
    robo = dados["result"]
    return robo["first_name"]   

def setMensagemParaSala(salaId, mensagem, apiKey):
   if(mensagem == ".."):
      modo = ""
      return "fui!"
   ENDPOINT = f"https://api.telegram.org/bot{apiKey}/sendMessage?chat_id={salaId}&text={mensagem}"
   resposta = requests.get(ENDPOINT) 
   print(">>>>")

def help():
   print("\n")
   print("cd        - Entra em uma sala")
   print("exit      - Sai do robô")
   print("help      - Exibe este menu")
   print("whoami    - Mostra o nome do robô no telegram")
   print("..        - Encerra o chat atual")  
   print("______________________________________________\n") 

def interpretador(comandos):
    global modo, texto
    match comandos:
       case "exit":
          sys.exit()
       case "whoami":
          meuNome =  getNomeRobo(APIKEY)
          print(f"Meu nome é {meuNome}")   
       case "help":
          help()   
       case "cd":
          modo = "s"
          salaId = input("Sala ID [-1001437264616]: ")
          if(salaId == ""):
             salaId="-1001437264616"

          while(modo == "s"):
             texto = prompt("s")
             if(texto==".."):
                 print("Exit of chat !\n")
                 modo=""
             if(modo=="s"):
                 setMensagemParaSala(salaId, texto, APIKEY)

######################## O MAIN COMEÇA AQUI #########################

primeiraMensagem()
while(APIKEY):
  interpretador(prompt(modo))
print("Você precisa colocar a API Key do robo do Telegram na constante APIKEY do codigo fonte!")



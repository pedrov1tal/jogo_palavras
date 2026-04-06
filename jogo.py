import random
import time
from colorama import init, Fore

init(autoreset=True)

print(Fore.BLUE + "=== JOGO DESCUBRA SUA PALAVRA ===")
nome = input(Fore.MAGENTA + "Nome do Jogador: ")

tempo_incial = time.time()

palavra = []
dica = []
erros = 0 
max_erros = 6

def carregar_palavras():
    try:
        with open("palavras.txt", "r", encoding="utf-8") as arq:
            dados = arq.readlines()
            for linha in dados:
                partes = linha.split(";")
                palavra.append(partes[0])
                dica.append(partes[1])

    except FileNotFoundError:
        print(Fore.RED + "Arquivo palavras.txt não encontrado") 
        exit(1)   # 1: Indica saida por erro de execução   
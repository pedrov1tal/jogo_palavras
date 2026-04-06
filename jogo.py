import random
import time
from colorama import init, Fore

init(autoreset=True)

print(Fore.BLUE + "=== JOGO DESCUBRA SUA PALAVRA ===")
nome = input(Fore.MAGENTA + "Nome do Jogador: ")

tempo_inicial = time.time()

palavra = []
dica = []
erros = 0 
max_erros = 6

def carregar_palavras():
    try:
        with open("palavras.txt", "r", encoding="utf-8") as arq:
            dados = arq.readlines()
            for linha in dados:
                partes = linha.strip().split(";")  # corrigido
                palavra.append(partes[0].upper())
                dica.append(partes[1])

    except FileNotFoundError:
        print(Fore.RED + "Arquivo palavras.txt não encontrado") 
        exit(1)

carregar_palavras()

num = random.randint(0, len(palavra)-1)

palavras = palavra[num]
dicas = dica[num]

letras_usadas = [palavras[0]]
palavra_escondida = ["_"] * len(palavras)

for i in range(0, len(palavras)):
    if palavras[i] == palavras[0]:
        palavra_escondida[i] = palavras[0]  # corrigido (= ao invés de ==)

carinhas = [
    "😀😀😀😀😀",
    "😡😀😀😀😀",
    "😡😡😀😀😀",
    "😡😡😡😀😀",
    "😡😡😡😡😀",
    "😱😱😱😱😱"
]

def mostrar_status():  # corrigido nome
    print(Fore.YELLOW + f"Status: {carinhas[erros]}")
    print(Fore.GREEN + f"Palavra: {' '.join(palavra_escondida)}")
    print(Fore.WHITE + f"Erros: {erros}/{max_erros}")

while True:
    if "".join(palavra_escondida) == palavras:
        print(Fore.GREEN + f"Parabéns {nome}! Você venceu 🎇🎇")
        break

    if erros == max_erros:
        print(Fore.RED + f"Bah, {nome}. Perdeu! Palavra era {palavras}")
        break

    mostrar_status()

    letras = input("Letra ou * para ver dica (perde 1 vida): ").upper()  # corrigido

    if letras == "*":
        if "*" in letras_usadas:
            print(Fore.RED + "Dica já Usada")
        else:
            print(Fore.YELLOW + f"Dica: {dicas}")
            erros += 1
            letras_usadas.append("*")

        continue

    if letras in letras_usadas:
        print(Fore.RED + "Letra já usada")
        continue

    if letras in palavras:
        print(Fore.GREEN + f"Letra '{letras}' encontrada!")
        for i in range(len(palavras)):
            if palavras[i] == letras:
                palavra_escondida[i] = letras
    else:
        erros += 1
        print(Fore.RED + f"Letra '{letras}' não existe na palavra...")

        tempo_final = time.time()
        duracao = tempo_final - tempo_inicial
        print(Fore.YELLOW + f"Jogo durou: {duracao:.2f} segundos")

import random
import time
from colorama import Fore, init

init(autoreset=True)

print(Fore.BLUE + "=== JOGO DESCUBRA SUA PALAVRA ===")
nome = input(Fore.MAGENTA + "Nome do Jogador: ")

tempo_inicial = time.time()
erros = 0
max_erros = 6


def carregar_palavras():
    palavras = []
    dicas = []

    try:
        with open("palavras.txt", "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                palavra, dica = linha.strip().split(";")
                palavras.append(palavra.upper())
                dicas.append(dica)
    except FileNotFoundError:
        print(Fore.RED + "Arquivo palavras.txt não encontrado")
        raise SystemExit(1)

    return palavras, dicas


def mostrar_status():
    print(Fore.YELLOW + f"Status: {carinhas[erros]}")
    print(Fore.GREEN + f"Palavra: {' '.join(palavra_escondida)}")
    print(Fore.WHITE + f"Erros: {erros}/{max_erros}")


def jogo_terminou():
    if "".join(palavra_escondida) == palavra_secreta:
        print(Fore.GREEN + f"Parabéns {nome}! Você venceu!")
        return True

    if erros == max_erros:
        print(Fore.RED + f"Bah, {nome}. Perdeu! Palavra era {palavra_secreta}")
        return True

    return False


def revelar_letra(letra):
    for indice, letra_atual in enumerate(palavra_secreta):
        if letra_atual == letra:
            palavra_escondida[indice] = letra


lista_palavras, lista_dicas = carregar_palavras()
indice_sorteado = random.randint(0, len(lista_palavras) - 1)
palavra_secreta = lista_palavras[indice_sorteado]
dica_atual = lista_dicas[indice_sorteado]

primeira_letra = palavra_secreta[0]
letras_usadas = [primeira_letra]
palavra_escondida = [
    primeira_letra if letra == primeira_letra else "_"
    for letra in palavra_secreta
]

carinhas = [
    "😀😀😀😀😀",
    "😡😀😀😀😀",
    "😡😡😀😀😀",
    "😡😡😡😀😀",
    "😡😡😡😡😀",
    "😱😱😱😱😱",
]

while True:
    if jogo_terminou():
        break

    mostrar_status()
    letra = input("Letra ou * para ver dica (perde 1 vida): ").upper()

    if letra == "*":
        if "*" in letras_usadas:
            print(Fore.RED + "Dica já usada")
            continue

        print(Fore.YELLOW + f"Dica: {dica_atual}")
        erros += 1
        letras_usadas.append("*")
        continue

    if letra in letras_usadas:
        print(Fore.RED + "Letra já usada")
        continue

    letras_usadas.append(letra)

    if letra in palavra_secreta:
        print(Fore.GREEN + f"Letra '{letra}' encontrada!")
        revelar_letra(letra)
        continue

    erros += 1
    print(Fore.RED + f"Letra '{letra}' não existe na palavra...")

duracao = time.time() - tempo_inicial
print(Fore.YELLOW + f"Jogo durou: {duracao:.2f} segundos")

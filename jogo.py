import random 
import time
import os

# arquivo de ranking
open("ranking_memoria.txt", "a").close()

def salvar_pontuacao(nome, pontos):
    with open("ranking_memoria.txt", "a") as arquivo:
        arquivo.write(f"{nome};{pontos}\n")

def mostrar_ranking():
    with open("ranking_memoria.txt", "r") as arquivo:
        linhas = arquivo.readlines()

    ranking = []
    for linha in linhas:
        nome, pontos = linha.strip().split(";")
        ranking.append((nome, int(pontos)))

    ranking.sort(key=lambda x: x[1], reverse=True)

    print("\n🏆 RANKING - MEMÓRIA 🏆")
    for i, (nome, pontos) in enumerate(ranking, start=1):
        print(f"{i}º - {nome}: {pontos} pontos")


temp = "🦣🦣🐪🐪🐯🐯🦓🦓🐢🐢🐋🐋🦜🦜🐧🐧"
figuras = list(temp)

print("="*40)
print("Bem-vindo ao Jogo da Memória dos Bichos!")
print("="*40)

jogador = input("Digite o nome do jogador: ")
pontos = 0

jogo = []
apostas = []

def preenche_matriz():
    for i in range(4):
        jogo.append([])
        apostas.append([])
        for j in range(4):
            num = random.randint(0, len(figuras)-1)
            jogo[i].append(figuras[num])
            apostas[i].append("🟥")
            figuras.pop(num)

preenche_matriz()

def mostra_tabuleiro():
    os.system("cls" if os.name == "nt" else "clear")
    print("     1   2   3   4")
    for i in range(4):
        print(i+1, end="  ")
        for j in range(4):
            print(f" {jogo[i][j]} ", end="") 
        print("\n")
    print("Memorize a posição dos bichos no tabuleiro...")
    time.sleep(2)

    print("Contagem Regressiva: ", end="")
    for i in range(10, 0, -1):
        print(i, end=" ", flush=True)
        time.sleep(1)

mostra_tabuleiro()

def mostra_apostas():
    os.system("cls" if os.name == "nt" else "clear")
    print("     1   2   3   4")
    for i in range(4):
        print(i+1, end="  ")
        for j in range(4):
            print(f" {apostas[i][j]} ", end="") 
        print("\n")

def faz_apostas(num):
    while True:
        mostra_apostas()
        posicao = input(f"{num} Coordenada (linha,coluna): ")
        if len(posicao) != 2:
            print("Informe algo como 12, 23...")
            time.sleep(2)
            continue
        try:
            x = int(posicao[0]) - 1
            y = int(posicao[1]) - 1

            if apostas[x][y] == "🟥":
                apostas[x][y] = jogo[x][y]
                break
            else:
                print("Você já escolheu essa posição.")
                time.sleep(2)
        except:
            print("Posição inválida.")
            time.sleep(2)
    return x, y

def verifica_tabuleiro():
    faltam = 0 
    for i in range(4):
        for j in range(4):
            if apostas[i][j] == "🟥":
                faltam += 1
    return faltam

tempo_inicial = time.time()

while True:
    x1, y1 = faz_apostas("1ª")
    x2, y2 = faz_apostas("2ª")
    mostra_apostas()

    if apostas[x1][y1] == apostas[x2][y2]:
        print("Parabéns! Você acertou!")
        pontos += 10
        contador = verifica_tabuleiro()

        if contador == 0:
            print("Você venceu o jogo!")
            break
        else:
            print(f"Faltam {contador//2} pares.")
            time.sleep(2)
    else:
        print("Errou!")
        pontos -= 5
        time.sleep(2)
        apostas[x1][y1] = "🟥"
        apostas[x2][y2] = "🟥"

tempo_final = time.time()
tempo_total = tempo_final - tempo_inicial

print(f"\nJogador: {jogador}")
print(f"Pontos: {pontos}")
print(f"Tempo: {tempo_total:.2f} segundos")

salvar_pontuacao(jogador, pontos)

ver = input("\nVer ranking? (s/n): ")
if ver.lower() == "s":
    mostrar_ranking()
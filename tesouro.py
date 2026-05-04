import random
import time
import os

# cria o arquivo
open("ranking.txt", "a").close()

print("="*45)
print("🏴‍☠️        TESOURO PERDIDO        🏴‍☠️")
print("="*45)

print("1 - Jogador único")
print("2 - Dois jogadores")

modo = input("Escolha o modo de jogo: ")

# nomes dos jogadores
if modo == "2":
    jogador1 = input("Nome do Jogador 1: ")
    jogador2 = input("Nome do Jogador 2: ")
    pontos1 = 100
    pontos2 = 100
    turno = 1
else:
    jogador1 = input("Nome do jogador: ")
    pontos1 = 100

tentativas_restantes = 10

mapa = []
tentativas = []

def cria_mapa():
    for i in range(4):
        mapa.append([])
        tentativas.append([])
        for j in range(4):
            mapa[i].append("🌊")
            tentativas[i].append("🟥")

cria_mapa()

# cria tesouros
tesouros = []

while len(tesouros) < 2:
    x = random.randint(0,3)
    y = random.randint(0,3)

    if (x,y) not in tesouros:
        tesouros.append((x,y))
        mapa[x][y] = "💎"

tesouros_encontrados = 0

def mostra_mapa():
    os.system("cls" if os.name == "nt" else "clear")
    print("     1   2   3   4")
    for i in range(4):
        print(i+1, end="  ")
        for j in range(4):
            print(f" {tentativas[i][j]} ", end="")
        print("\n")

def escolher_posicao():
    while True:
        posicao = input("Digite posição (linha,coluna): ")

        if len(posicao) != 2:
            print("Ex: 23")
            time.sleep(2)
            continue

        try:
            x = int(posicao[0]) - 1
            y = int(posicao[1]) - 1

            if tentativas[x][y] == "🟥":
                return x,y
            else:
                print("Você já cavou aqui!")
                time.sleep(2)
        except:
            print("Posição inválida")
            time.sleep(2)

# salva pontuação
def salvar_pontuacao(nome, pontos):
    with open("ranking.txt", "a") as arquivo:
        arquivo.write(f"{nome};{pontos}\n")

# mostra ranking
def mostrar_ranking():
    try:
        with open("ranking.txt", "r") as arquivo:
            linhas = arquivo.readlines()

        ranking = []

        for linha in linhas:
            nome, pontos = linha.strip().split(";")
            ranking.append((nome, int(pontos)))

        ranking.sort(key=lambda x: x[1], reverse=True)

        print("\n🏆 RANKING DOS JOGADORES 🏆")
        for i, (nome, pontos) in enumerate(ranking, start=1):
            print(f"{i}º - {nome}: {pontos} pontos")

    except FileNotFoundError:
        print("Nenhum ranking encontrado ainda.")

tempo_inicial = time.time()

################ JOGO ################

while True:

    mostra_mapa()

    if modo == "2":
        if turno == 1:
            jogador_atual = jogador1
            pontos_atual = pontos1
        else:
            jogador_atual = jogador2
            pontos_atual = pontos2

        print(f"Turno de: {jogador_atual}")
        print(f"Pontuação: {pontos_atual}")
    else:
        print(f"Pontuação: {pontos1}")

    print(f"Tentativas restantes: {tentativas_restantes}")

    x,y = escolher_posicao()

    if (x,y) in tesouros:

        tentativas[x][y] = "💎"
        tesouros_encontrados += 1

        if modo == "2":
            if turno == 1:
                pontos1 += 10
            else:
                pontos2 += 10
        else:
            pontos1 += 10

        mostra_mapa()

        print(f"🎉 {jogador_atual if modo=='2' else jogador1} encontrou um tesouro!")
        print("💰 +10 pontos")

        if tesouros_encontrados == 2:
            print("Todos os tesouros foram encontrados!")
            break

        time.sleep(3)

    else:

        tentativas[x][y] = "❌"
        tentativas_restantes -= 1

        if modo == "2":
            if turno == 1:
                pontos1 -= 10
            else:
                pontos2 -= 10
        else:
            pontos1 -= 10

        # dica quente/frio
        distancias = []
        for tx,ty in tesouros:
            dist = abs(x-tx) + abs(y-ty)
            distancias.append(dist)

        if min(distancias) <= 2:
            print("🔥 Você está perto!")
        else:
            print("❄️ Você está longe!")

        time.sleep(2)

    if tentativas_restantes == 0:
        print("Tentativas acabaram!")
        break

    if modo == "2":
        turno = 2 if turno == 1 else 1

tempo_final = time.time()
tempo_total = tempo_final - tempo_inicial

print("\n🗺️ MAPA COMPLETO")

print("     1   2   3   4")
for i in range(4):
    print(i+1, end="  ")
    for j in range(4):
        print(f" {mapa[i][j]} ", end="")
    print("\n")

print("================================")

# salvar pontuação no arquivo
if modo == "2":
    salvar_pontuacao(jogador1, pontos1)
    salvar_pontuacao(jogador2, pontos2)
else:
    salvar_pontuacao(jogador1, pontos1)

# resultado final
if modo == "2":
    print(f"{jogador1}: {pontos1} pontos")
    print(f"{jogador2}: {pontos2} pontos")

    if pontos1 > pontos2:
        print(f"🏆 {jogador1} venceu!")
    elif pontos2 > pontos1:
        print(f"🏆 {jogador2} venceu!")
    else:
        print("Empate!")
else:
    print(f"Jogador: {jogador1}")
    print(f"Pontuação final: {pontos1}")

print(f"Tempo de jogo: {tempo_total:.2f} segundos")
print("================================")

# mostrar ranking
ver = input("\nDeseja ver o ranking? (s/n): ")

if ver.lower() == "s":
    mostrar_ranking()
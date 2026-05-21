import random

baralho = [
    ["Toyota Yaris Cross",    175,  36, 2024],
    ["Ferrari F40",           324, 120, 1987],
    ["Lamborghini Aventador", 350,  90, 2011],
    ["Bugatti Chiron",        420, 100, 2016],
    ["Porsche 911",           310,  64, 2023],
    ["McLaren P1",            350,  72, 2013],
    ["Audi R8",               330,  83, 2021],
    ["BYD Song Plus",         170,  60, 2023],
]
def distribuir ():
    deck = [carta[:] for carta in baralho]
    random.shuffle(deck)
    meio = len(deck)/2
    mao1 = deck[meio:]
    mao2 = deck[:meio]
    return mao1, mao2


def menu():
    while True:
        print("----------------------------------------------")
        print("       SUPER TRUNFO — CARROS  ")
        print("----------------------------------------------")
        print("  [1]  Single Player  (você vs. Computador)")
        print("----------------------------------------------")
        print("  [2]  Multiplayer    (2 jogadores)")
        print("----------------------------------------------")
        print("  [3]  Sair")
        print("----------------------------------------------")
        jogar = input("  Escolha uma opcao: ").strip()
    
        if jogar == "1":
            print("   Você ira jogar no modo Singleplayer, (Você vs Computador).   ")

            
        elif jogar == "2":
            print ("  Você ira jogar no modo Multiplayer, (Você vs Player2).   ")

        elif jogar == "3":
            print(   "Obrigado por Jogar o nosso super trunfo.    ")
            break

        else:
            print ("Número Invalido!")
menu()


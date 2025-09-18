from random import choices
import time

def mostrar_roleta(simbolos):
    print("╔════════════════════╗")
    print(f"║  {simbolos[0]}  |  {simbolos[1]}  |  {simbolos[2]}  ║")
    print("╚════════════════════╝")

def tempo(num):
    time.sleep(num)

print("=-"*15)
print(f"{'Bem vindo ao nosso cassino':^30}")
print("=-"*15)

icones = ["🎲", "🎱", "🍀"]

while True:
    while True:
        giros = input('Quantos giros você deseja?   [1x | 5x | 10x] ')

        if giros  in '1 5 10':
            break
        else:
            print("Opção invalida, informe novamente:")

    giros = int(giros)


    for i in range(giros):
        resultado = choices(icones, k=3)
        print('Girando...')
        tempo(1)
        mostrar_roleta(resultado)
        if resultado[0] == resultado[1] == resultado[2]:
            print("🎉 JACKPOT!!! Você ganhou! 🎉")
        else:
            print("😢 Não foi dessa vez... tente de novo!")
        tempo(0.5)
    continuar = input('Deseja Continuar?  [sim / não] ').lower().strip()[0]
    if continuar == "n":
        break
tempo(0.5)
print('<<<VOLTE SEMPRE>>>')

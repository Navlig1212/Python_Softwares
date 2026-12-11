import random
import os 
from time import sleep

#Limpa a tela antes de comecar o programa
os.system('cls')

jogos = ["GOD OF WAR", "RESIDENT EVIL", "ELDEN RING", "THE LEGEND OF ZELDA", "GTA VI", "HOLLOW KNIGHT"]
animes = ["ONE PIECE", "DRAGON BALL", "BLACK CLOVER", "JOJO STEEL BALL RUN", "EVANGELION", "JUJUTSO KAISEN"]
series = ["SUPERNATURAL", "REACHER", "THE WALKING DEAD", "ROUND SIX", "ALICE IN BORDERLAND" , "BREAKING BAD"]


#Código para escolher o tema do jogo
while True:
    while True:

        opc = input('Digite o tema do jogo: \n- Jogos  [J]\n- Animes [A]\n- Series [S]\nO que deseja:').upper().strip()
        os.system('cls')

        if opc.isalpha() == False or len(opc) != 1:
            print('-' * 30)
            print('\033[31mApenas 1 Caractere é permitido!!!\033[m')
            print('-' * 30)

        elif opc != "J" and opc != "A" and opc != "S":
            print('-' * 30)
            print('\033[31mOpção Invalidas!!!\033[m')
            print('-' * 30)

        else:
            if opc == "J":
                opc = jogos
                break

            elif opc == "A":
                opc = animes
                break

            elif opc == "S":
                opc = series
                break

    print(f"Perfeito, tema escolhido com sucesso!, agora vamos começar o jogo..."  )
    sleep(2)

        

    palavra_secreta = random.choice(opc)
    letras_acertadas = []
    letras_erradas = []
    tentativas = 6


    print(f"{' JOGO DA FORCA, TEMA:  ' + ('JOGOS' if opc == jogos else 'ANIMES' if opc == animes else 'SERIES'):-^40}")
    print('Escolhendo palavra secreta...')
    sleep(1)

    while tentativas > 0:
        exibicao = ""
        for letra in palavra_secreta:
            if letra in letras_acertadas or letra == " ":
                exibicao += letra + " "
            else:
                exibicao += "_ "

        print(f"\nPalavra: {exibicao}")
        print(f"Tentativas restantes: {tentativas}")
        print(f"Letras erradas: {', '.join(letras_erradas)}")

        
        if "_" not in exibicao:
            print(f"\n{' PARABÉNS, VOCÊ VENCEU! ':*^40}")
            break
        chute = input("\nDigite uma letra: ").strip().upper()

        if len(chute) != 1 or not chute.isalpha():
            print("Digite apenas UMA letra válida!")
            continue

        if chute in letras_acertadas or chute in letras_erradas:
            print("Você já tentou essa letra!")
            continue

        if chute in palavra_secreta:
            print(f"Boa! A letra '{chute}' está correta")
            letras_acertadas.append(chute)
        else:
            print(f"Ops! A letra '{chute}' não existe.")
            letras_erradas.append(chute)
            tentativas -= 1

    if tentativas == 0:
        os.system('cls')
        print(f"\n{' GAME OVER! ':-^40}")
        print(f"A palavra era: {palavra_secreta}")

    while True:
        repeat = input("\nDeseja jogar novamente? (S/N): ").strip().upper()
        if repeat == "S":
            break
        elif repeat == "N":
            print("Obrigado por jogar! Até a próxima.")
            input('Pressione Enter para fechar')
            exit()
                
        else:
            os.system('cls')
            print("Digite apenas S ou N!")
        
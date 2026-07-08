import random

while True:

    numero_secreto = random.randint(1, 100)
    tentativas = 0
    historico = ()

    print("\n" + "=" * 40)
    print("JOGO DE ADIVINHAÇÃO")
    print("Adivinhe o número entre 1 e 100")
    print("Você tem 7 tentativas!")
    print("=" * 40)

    while tentativas < 7:

        while True:
            try:
                chute = int(input(f"\n[{tentativas + 1}/7] Seu palpite: "))
                if 1 <= chute <= 100:
                    break
                print("Digite um número entre 1 e 100.")
            except ValueError:
                print("Digite apenas números!")

        tentativas += 1
        historico = historico + (chute,)   # tupla imutável → recria a cada palpite

        if chute == numero_secreto:
            print(f"\nAcertou em {tentativas} tentativa(s)!")
            break
        elif chute < numero_secreto:
            print("Muito baixo!")
        else:
            print("Muito alto!")

    else:
        print(f"\nSuas tentativas acabaram! O número era {numero_secreto}.")

    print("\nSeus palpites:", " → ".join(str(n) for n in historico))

    while True:
        resposta = input("\nJogar novamente? (s/n): ").strip().lower()
        if resposta in ("s", "n"):
            break
        print("Digite apenas 's' ou 'n'.")

    if resposta == "n":
        print("\nAté a próxima!")
        break
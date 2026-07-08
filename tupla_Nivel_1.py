produtos = ()
total_preco = 0
quantidade_acima_100 = 0
mais_caro = None

print("=" * 40)
print("  SISTEMA DE CADASTRO DE PRODUTOS")
print("=" * 40)
print('Digite "sair" para encerrar.\n')

while True:

    nome = input("Nome do produto: ").strip()

    if nome.lower() == "sair":
        break

    
    while True:
        try:
            preco = float(input("Preço (R$): "))
            if preco >= 0:
                break
            print("Preço não pode ser negativo.")
        except ValueError:
            print(" Digite um número válido.")

    
    produtos = produtos + ((nome, preco),)
    total_preco += preco

    if preco > 100:
        quantidade_acima_100 += 1

    if mais_caro is None or preco > mais_caro[1]:
        mais_caro = (nome, preco)

    print(f'"{nome}" cadastrado!\n')


print("\n" + "=" * 40)
print("         RELATÓRIO FINAL")
print("=" * 40)

if len(produtos) == 0:
    print("Nenhum produto cadastrado.")

else:
    media = total_preco / len(produtos)

    print(f"Total cadastrados  : {len(produtos)}")
    print(f"Produto mais caro  : {mais_caro[0]} (R$ {mais_caro[1]:.2f})")
    print(f"Média de preços    : R$ {media:.2f}")
    print(f"Acima de R$ 100   : {quantidade_acima_100}")

    print("\nLista de produtos:")
    print("-" * 40)
    for i, p in enumerate(produtos, start=1):
        print(f"  {i}. {p[0]:<20} R$ {p[1]:>8.2f}")

print("=" * 40)
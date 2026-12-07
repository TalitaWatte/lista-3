# O DESAFIO DO CHEFÃO (A Loja da Taverna): Crie um sistema completo que integre todos os organizadores em um único código:
# * Uma variável fixa OURO_INICIAL = 100.
# * Uma tupla heroi = ("Aventureiro", "Guilda de Bronze").
# * Uma lista padronizada produtos = ["Espada de Aço", "Escudo", "Poção de Vida"] pareada com um array precos = array('f', [45.50, 30.00, 15.25]).
# * Uma lista vazia mochila = [].
# * Um laço while que mostre o catálogo com índices e preços, pergunte qual item o jogador deseja comprar (ou -1 para sair), verifique com if/else se o ouro atual
# é suficiente, desconte o preço, adicione o item na mochila com .append() e, ao sair, imprima a ficha completa do herói, os itens comprados e o ouro restante.

from array import array

ouro_inicial = 100
heroi = ("Aventureiro", "Guilda de Bronze")
produtos = ["Espada de Aço", "Escudo", "Poção de Vida"]
precos = array('f', [45.50, 30.00, 15.25])
mochila = []
ouro = ouro_inicial

while True:
    print("\nCatálogo:")
    for i in range(len(produtos)):
        print(f"{i}: {produtos[i]} - R$ {precos[i]}")

    escolha = int(input("Digite o número do item que deseja comprar (ou -1 para sair): "))

    if escolha == -1:
        break

    if 0 <= escolha < len(produtos):
        if ouro >= precos[escolha]:
            ouro -= precos[escolha]
            mochila.append(produtos[escolha])
            print(f"Item comprado: {produtos[escolha]}")
        else:
            print("Ouro insuficiente.")
    else:
        print("Opção inválida.")

print(f"\nFicha completa do herói:")
print(f"Nome: {heroi[0]}")
print(f"Guilda: {heroi[1]}")
print(f"Itens comprados: {', '.join(mochila)}")
print(f"Ouro restante: R$ {ouro}")
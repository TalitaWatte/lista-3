# O Mochilão do Aventureiro: Crie mochila = ["Corda", "Tocha", "Poção", "Mapa"]. 
# Exiba na tela o item equipado (índice 0) e o último item (índice -1). 
# Depois, substitua "Tocha" por "Lanterna Mágica" diretamente pelo índice e imprima a mochila atualizada.

mochila = ["Corda", "Tocha", "Poção", "Mapa"]
print(f"Item equipado: {mochila[0]}")
print(f"Último item: {mochila[-1]}")
mochila[1] = "Lanterna Mágica"
print(f"Mochila atualizada: {mochila}")
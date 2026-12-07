# Porteiro do Corujão (in e len()): Crie uma lista com o nome de 5 amigos convidados para uma noite de jogos. 
# Peça ao usuário para digitar um nome e use if nome in convidados: para responder se a entrada está liberada ou barrada,
# exibindo também o total de convidados com len().


convidados = ["Alana", "Alice", "Arthur", "Alvino", "Alaude"]
nome = input("Digite o nome do convidado: ")
if nome in convidados:
    print(f"{nome} está na lista de convidados.")
else:
    print(f"{nome} não está na lista de convidados.")
print(f"Total de convidados: {len(convidados)}")
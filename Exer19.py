# Simulador de Cadeado (Testando o TypeError): Crie a tupla servidor = ("192.168.0.1", 8080, "Brasil"). 
# Exiba os dados na tela, escreva em um comentário # servidor[1] = 9090 explicando por que o Python não permite alterar apenas a porta, 
# e crie uma nova tupla chamada servidor_atualizado caso precise mudar a porta para 9090.

servidor = ("192.168.0.1", 8080, "Brasil")
print(f"Endereço IP: {servidor[0]}")
print(f"Porta: {servidor[1]}")
print(f"País: {servidor[2]}")

# O Python não permite alterar apenas a porta porque as tuplas são imutáveis, ou seja, seus elementos não podem ser modificados após a criação.
servidor_atualizado = (servidor[0], 9090, servidor[2])
print(f"Servidor atualizado: {servidor_atualizado}")
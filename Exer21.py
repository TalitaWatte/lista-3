# Cardápio da Cantina com Centavos (Array 'f'): Crie precos = array('f', [5.50, 3.25, 12.00, 7.80]) usando ponto decimal. 
# Peça o código do lanche (0 a 3) e o valor em dinheiro que o aluno tem. Use if/else para calcular o troco ou avisar quanto dinheiro falta.

from array import array

precos = array('f', [5.50, 3.25, 12.00, 7.80])
codigo_lanche = int(input("Digite o código do lanche (0 a 3): "))
valor_dinheiro = float(input("Digite o valor em dinheiro que o aluno tem: "))

if 0 <= codigo_lanche <= 3:
    preco_lanche = precos[codigo_lanche]
    if valor_dinheiro >= preco_lanche:
        troco = valor_dinheiro - preco_lanche
        print(f"Troco: R$ {troco}")
    else:
        dinheiro_falta = preco_lanche - valor_dinheiro
        print(f"Dinheiro insuficiente. Faltam R$ {dinheiro_falta}")
else:
    print("Código do lanche inválido.")
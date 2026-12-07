# Calendário Escolar Protegido: Guarde os 5 dias úteis da semana em uma tupla dias_aula = ("Segunda", "Terça", "Quarta", "Quinta", "Sexta"). 
# Peça para o usuário digitar um número de 1 a 5, converta para o índice correto (numero - 1) e exiba o dia correspondente.

dias_aula = ("Segunda", "Terça", "Quarta", "Quinta", "Sexta")
numero = int(input("Digite um número de 1 a 5 para ver o dia da semana correspondente: "))

if 1 <= numero <= 5:
    dia_correspondente = dias_aula[numero - 1]
    print(f"O dia correspondente é: {dia_correspondente}")  
else:
    print("Número inválido. Por favor, digite um número entre 1 e 5.")
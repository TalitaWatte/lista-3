# Boletim Escolar Automatizado: Crie um array vazio notas = array('f', []). Use um laço for de 4 voltas para pedir as notas bimestrais (float) e inseri-las no array. 
# Depois, some todas as notas, calcule a média e exiba "Aprovado" (>= 7.0), "Recuperação" (>= 5.0) ou "Reprovado" (< 5.0).


from array import array

notas = array('f', [])
for i in range(4):
    nota = float(input(f"Digite a nota do bimestre {i + 1}: "))
    notas.append(nota)

soma = sum(notas)
media = soma / len(notas)

if media >= 7.0:
    print("Aprovado")
elif media >= 5.0:
    print("Recuperação")
else:
    print("Reprovado")
# Cronômetro de Corrida (Array 'f' com Variáveis): Peça o tempo (em segundos, float) de 3 voltas de um carro na pista, armazene em variáveis separadas 
# e depois coloque-as dentro de tempos = array('f', [...]). Percorra o array exibindo cada tempo formatado com duas casas decimais (:.2f).

from array import array

volta1 = float(input("Digite o tempo da primeira volta (em segundos): "))
volta2 = float(input("Digite o tempo da segunda volta (em segundos): "))
volta3 = float(input("Digite o tempo da terceira volta (em segundos): "))

tempos = array('f', [volta1, volta2, volta3])

print("Tempos das voltas:")
for tempo in tempos:
    print(f"{tempo}")
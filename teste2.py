import random

lista = []
for i in range(1,5):
  nome = input(f"informe o nome {i}°:")
  lista.append(nome)
escolhido = random.choice(lista)
print("o nome escolhido é {}".format(escolhido))

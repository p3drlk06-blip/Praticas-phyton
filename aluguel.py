import os
os.system("cls")

dias= int(input("Por quantos dias o carro foi Alugado?"))
km = float(input("qual a quantidade de Km Pecorridos com o Carro?"))
carro = (dias * 60) + (km * 0.15)

print("o valor total é {:.2f}".format(carro))
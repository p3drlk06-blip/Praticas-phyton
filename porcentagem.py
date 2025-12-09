import os
os. system("cls")

salario = float(input("Quanto esta recebendo atualmente ?"))

valor = salario + (salario * 15/100)

print("O salario atual é {:.2f} e receberá um aumento de 15%, ficando {:.2f}".format(salario,valor))
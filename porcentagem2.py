import os
os.system("cls")

valor = float(input("Informe o valor do Produto: " ))
valor2 = valor - (valor * 5/100)

print("O produto ganho um desconto de 5% " )
print("O valot total {:.2f}".format(valor2))
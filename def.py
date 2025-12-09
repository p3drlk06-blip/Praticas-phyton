import math
import os
os. system ("cls")

def quadrado(numero):
   
    if numero < 0:
        return False
    raiz = int (math.sqrt(numero))
    return raiz * raiz == numero
numero = int(input ("digite um numero:"))

if quadrado(numero):
    print (f"o {numero} é um quadrado inteior")
else:
    print(f"O {numero} não um quadrado inteiro" )    


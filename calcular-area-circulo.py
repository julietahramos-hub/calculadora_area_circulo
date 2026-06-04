 # Paso1: Solicitar al usuario el dato del radio del circulo
import math


radio = float(input ("Por favor, ingresar el radio del circulo: "))


 # Paso2: Calcular el area del circulo utilizando la formula area = pi *radio^2
area = math.pi * radio **2

 # Paso3:Mostrar al usuario el area calculada
print ("El area calculada del circulo con radio ", radio, "es: ", area)

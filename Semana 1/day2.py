
#Variables y tipos de bariables Ejemplos Y como se deben de usar

#nombre = "Carlos"                                       str
#altura = 1.75                                          float
#es_estudiante = True                                   bool
#amigos = ["Ana", "Luis", "Sofía"]                      list
#direccion = {"ciudad": "Madrid", "pais": "España"}     dict

#A continuacion calcularemos el area de un triangulo
#Utilizando la formula Base por altura

import math  # Importamos funciones matemáticas

# Pedimos los lados del triángulo
a = float(input("Ingrese lado a en cm: "))
b = float(input("Ingrese lado b en cm: "))
c = float(input("Ingrese lado c en cm: "))  

# Calculamos el semiperímetro
s = (a + b + c) / 2

# Aplicamos la fórmula de Herón
area = math.sqrt(s * (s - a) * (s - b) * (s - c))

# Mostramos el resultado
print(f"El área del triángulo es: {area} cm²")

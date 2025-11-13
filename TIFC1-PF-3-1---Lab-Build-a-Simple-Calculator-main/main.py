# Laboratorio 18.7 -CALCULADORA - Paola Gonzalez
print("CALCULADORA SUMA")

num1 = float(input("Ingresa el Primer Numero: "))
num2 = float(input("Ingresa el Segundo Numero: "))

result = num1 + num2

if result.is_integer():
    result = int(result)

print("La Suma es:", result)

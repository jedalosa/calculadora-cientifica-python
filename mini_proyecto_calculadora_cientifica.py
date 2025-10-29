"""
Mini Proyecto: Calculadora Científica
Semana 1 - Ruta Híbrida Python Developer
Autor: Jesús López
"""

import math

def mostrar_menu():
    print("\n===== CALCULADORA CIENTÍFICA =====")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Potencia")
    print("6. Raíz cuadrada")
    print("7. Factorial")
    print("8. Salir")

def obtener_numero(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Error: Ingresa un número válido.")

def calcular():
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-8): ")
        
        if opcion == "1":  # Sumar
            a = obtener_numero("Número 1: ")
            b = obtener_numero("Número 2: ")
            print(f"Resultado: {a + b}")
        elif opcion == "2":  # Restar
            a = obtener_numero("Número 1: ")
            b = obtener_numero("Número 2: ")
            print(f"Resultado: {a - b}")
        elif opcion == "3":  # Multiplicar
            a = obtener_numero("Número 1: ")
            b = obtener_numero("Número 2: ")
            print(f"Resultado: {a * b}")
        elif opcion == "4":  # Dividir
            a = obtener_numero("Número 1: ")
            b = obtener_numero("Número 2: ")
            try:
                print(f"Resultado: {a / b}")
            except ZeroDivisionError:
                print("Error: No se puede dividir entre cero.")
        elif opcion == "5":  # Potencia
            a = obtener_numero("Base: ")
            b = obtener_numero("Exponente: ")
            print(f"Resultado: {math.pow(a, b)}")
        elif opcion == "6":  # Raíz cuadrada
            a = obtener_numero("Número: ")
            if a < 0:
                print("Error: No se puede calcular raíz cuadrada de un número negativo.")
            else:
                print(f"Resultado: {math.sqrt(a)}")
        elif opcion == "7":  # Factorial
            a = obtener_numero("Número: ")
            if a < 0 or a % 1 != 0:
                print("Error: No se puede calcular factorial de un número negativo o entero.")
            else:
                a = int(a)
                print(f"Resultado: {int(math.factorial(a))}")
        elif opcion == "8":  # Salir de la Calculadora
            print("Saliendo de la calculadora...")
            break
        else:
            print("Opción no válida. Intenta nuevamente.")

if __name__ == "__main__":
    calcular()

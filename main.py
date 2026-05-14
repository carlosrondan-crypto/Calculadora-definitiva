/******************************************************************************

Welcome to GDB Online.
  GDB online is an online compiler and debugger tool for C, C++, Python, PHP, Ruby, 
  C#, OCaml, VB, Perl, Swift, Prolog, Javascript, Pascal, COBOL, HTML, CSS, JS
  Code, Compile, Run and Debug online from anywhere in world.

*******************************************************************************/
def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def multiplicacion(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Error: división por cero"
    return a / b

# Diccionario para asociar operaciones con funciones
operaciones = {
    "+": suma,
    "-": resta,
    "*": multiplicacion,
    "/": division
}

# Programa principal
def calculadora():
    print("Calculadora básica")
    print("Operaciones disponibles: +, -, *, /")

    try:
        a = float(input("Introduce el primer número: "))
        operacion = input("Introduce la operación: ")
        b = float(input("Introduce el segundo número: "))

        if operacion in operaciones:
            resultado = operaciones[operacion](a, b)
            print("Resultado:", resultado)
        else:
            print("Operación no válida")

    except ValueError:
        print("Error: introduce valores numéricos válidos")

# Ejecutar la calculadora
if __name__ == "__main__":
    calculadora()
num = 8

def sumatoria(num):
    arreglo_numero = [0] * num
    total = 0
    total2 = 0

    for i in range(num):
        arreglo_numero[i] = int(input("Ingrese un numero:\n"))
        total = total + arreglo_numero[i]
        total2 += arreglo_numero[i]
    return total

def main():
    print("Sumatoria numeros - arreglos unidimensional (lista: renglon o columna)")
    print("Ingrese un numero")
    resultado = sumatoria(num)
    print("El resultado de la sumatoria es: ", resultado)

if __name__ == "__main__":
    main()
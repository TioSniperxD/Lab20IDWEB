#5. Programa iterativo y sin confiar en el usuario. Pedir un número N mayor o igual a 3. 
#Generar una matriz NxN llena con números desde 1 hasta N², ordenados en forma de espiral, por ejemplo: 
#Puedes usar cualquier estructura de datos 
def generar_matriz_espiral():
    print("Generador de Matriz en Espiral")

    while True:
        try:
            n = int(input("Ingrese un número N (mayor o igual a 3): "))
            if n>= 3:
                break
            else:
                print("Error: el número debe ser mayor o igual a 3. ")
        except ValueError:
            print("Error: Entrada no valida. Ingrese un numero entero. ")
    matriz =[[0]*n for _ in range(n)]

    arriba =0
    abajo=n-1
    izquierda =0
    derecha = n-1

    contador = 1
    limite_maximo=n*n

    while contador <= limite_maximo:
        for i in range(izquierda, derecha +1):
            matriz[arriba][i]=contador
            contador +=1
        arriba +=1

        for i in range(arriba, abajo +1):
            matriz[i][derecha]=contador
            contador+=1
        derecha-=1

        if arriba<=abajo:
            for i in range(derecha, izquierda -1,-1):
                matriz[abajo][i]=contador
                contador+=1
            abajo-=1
        
        if izquierda<= derecha:
            for i in range(abajo, arriba -1,-1):
                matriz[i][izquierda] = contador
                contador += 1
            izquierda += 1
    print(f"\nMatriz Espiral de {n}x{n}:")
    ancho = len(str(n * n))

    for fila in matriz:
        fila_formateada=" ".join([f"{num:>{ancho}}" for num in fila])
        print(fila_formateada)
if __name__ == "__main__":
    generar_matriz_espiral()
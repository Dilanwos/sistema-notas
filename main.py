# ===== main.py =====

from notas import calcular_promedio, clasificar_nota

def main():
    notas = []

    cantidad = int(input("¿Cuántas notas desea ingresar?: "))

    for i in range(cantidad):
        nota = float(input(f"Ingrese la nota #{i + 1}: "))
        notas.append(nota)

    promedio = calcular_promedio(notas)
    clasificacion = clasificar_nota(promedio)

    print("\n===== RESULTADOS =====")
    print(f"Notas: {notas}")
    print(f"Promedio: {promedio:.2f}")
    print(f"Clasificación: {clasificacion}")

if __name__ == "__main__":
    main()
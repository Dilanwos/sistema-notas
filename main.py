# ===== main.py =====

from notas import reporte

def main():
    notas = []

    cantidad = int(input("¿Cuántas notas desea ingresar?: "))

    for i in range(cantidad):
        nota = float(input(f"Ingrese la nota #{i + 1}: "))
        notas.append(nota)

    resultado = reporte(notas)

    print("\n===== RESULTADOS =====")
    print(f"Notas: {resultado['notas']}")
    print(f"Promedio: {resultado['promedio']:.2f}")
    print(f"Clasificación: {resultado['clasificacion']}")

if __name__ == "__main__":
    main()
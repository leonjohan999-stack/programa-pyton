# ------------------------------
# Problema 5: Horas trabajadas por equipo
# ------------------------------

# Función módulo para calcular total y clasificar jornada
def calcular_total_y_clasificacion(horas_recurso):
    # Sumar todas las horas de la semana
    total_horas = sum(horas_recurso[1:])  # Se salta el primer valor que es el nombre
    
    # Definir el umbral de horas estándar
    UMBRAL = 40
    
    # Clasificar la jornada
    if total_horas > UMBRAL:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar o inferior"
    
    return total_horas, clasificacion


# Función principal
def main():
    # Crear la matriz: cada fila es [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_recursos = [
        ["Carlos", 8, 8, 8, 8, 8],
        ["María", 9, 9, 9, 9, 9],
        ["Luis", 7, 7, 7, 7, 7],
        ["Ana", 8, 8, 8, 8, 9]
    ]
    
    # Mostrar encabezado de la salida
    print("=" * 70)
    print(f"{'Nombre del Recurso':<20} {'Total de horas semanales':<25} {'Clasificación':<25}")
    print("-" * 70)
    
    # Recorrer cada recurso de la matriz
    for recurso in matriz_recursos:
        nombre = recurso[0]
        total, clasificacion = calcular_total_y_clasificacion(recurso)
        
        # Imprimir los datos formateados
        print(f"{nombre:<20} {total:<25} {clasificacion:<25}")
    
    print("=" * 70)


# Ejecutar el programa
if __name__ == "__main__":
    main()
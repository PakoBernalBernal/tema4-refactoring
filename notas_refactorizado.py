def calcular_media(nota1, nota2, nota3):
    """Calcula la media aritmética de tres notas."""
    return (nota1 + nota2 + nota3) / 3

def obtener_calificacion_texto(media):
    """Convierte la nota numérica en una etiqueta de texto."""
    if media >= 9:
        return "Sobresaliente"
    elif media >= 7:
        return "Notable"
    elif media >= 5:
        return "Aprobado"
    else:
        return "Suspenso"

def mostrar_resultado_alumno(nombre, n1, n2, n3):
    """Muestra por pantalla el informe del alumno."""
    media = calcular_media(n1, n2, n3)
    calificacion = obtener_calificacion_texto(media)
    
    print(f"Alumno: {nombre}")
    print(f"Nota 1: {n1} | Nota 2: {n2} | Nota 3: {n3}")
    print(f"Media: {media:.2f}")
    print(f"Resultado: {calificacion}")
    print("-" * 20)

def main():
    mostrar_resultado_alumno("Ana García", 8, 7, 9)
    mostrar_resultado_alumno("Luis Pérez", 4, 5, 3)
    mostrar_resultado_alumno("Marta Gómez", 6, 7, 5)

if __name__ == "__main__":
    main()
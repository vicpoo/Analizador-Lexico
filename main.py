#main.py
import argparse
from utils_lexico import (
    cargar_diccionario,
    analizar_texto,
    escribir_salida
)


def main():
    parser = argparse.ArgumentParser(
        description="Analizador léxico para palabras válidas en español. "
                    "Simula la fase de análisis léxico de un compilador."
    )
    
    parser.add_argument(
        "diccionario",
        help="Archivo con palabras válidas (CSV o TXT). "
             "CSV debe tener formato: Número, Frecuencia, Alfabético"
    )
    parser.add_argument(
        "texto_entrada",
        help="Archivo de texto a analizar (contenido en español)"
    )
    parser.add_argument(
        "salida",
        help="Archivo donde se guardarán los tokens clasificados"
    )
    
    args = parser.parse_args()
    
    print("=== Analizador Léxico para Español ===")
    print("Cargando diccionario…")
    diccionario = cargar_diccionario(args.diccionario)
    
    if not diccionario:
        print("Error: No se pudo cargar el diccionario o está vacío.")
        return
    
    print(f"✓ Diccionario cargado con {len(diccionario)} palabras distintas.")
    
    print("Analizando texto…")
    resultados = analizar_texto(args.texto_entrada, diccionario)
    
    if not resultados:
        print("Error: No se generaron resultados del análisis.")
        return
    
    print(f"✓ Texto analizado: {len(resultados)} tokens encontrados.")
    
    print("Guardando salida…")
    exito = escribir_salida(args.salida, resultados)
    
    if exito:
        print(f"✓ Resultados guardados en: {args.salida}")
        print("Proceso terminado exitosamente.")
    else:
        print("✗ Error guardando los resultados.")


if __name__ == "__main__":
    main()
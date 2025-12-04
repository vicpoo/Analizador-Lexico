#utils_lexico
import csv
import re

ER_PALABRA_BASICA = re.compile(r"^[a-záéíóúüñ]+$")
ER_PUNTUACION = re.compile(r"^[.,;:¿?¡!]+$")
ER_DIGITO = re.compile(r"^\d+$")

TOKENIZER = re.compile(r"[a-záéíóúüñ]+|\d+|[.,;:¿?¡!]")


def cargar_diccionario(path):
    """
    Carga las palabras válidas desde un archivo CSV o TXT.
    Esta función es flexible y maneja ambos formatos mencionados en el proyecto.
    """
    dic = set()
    
    try:
        if path.endswith('.csv'):
            with open(path, encoding="utf-8") as file:
                reader = csv.reader(file)
                primera_linea = next(reader, None)
                if primera_linea and any(not cell.strip().isdigit() for cell in primera_linea if cell):
                    pass
                elif primera_linea:
                    procesar_fila_csv(primera_linea, dic)
                
                for row in reader:
                    procesar_fila_csv(row, dic)
        
        else:  # Archivo TXT
            with open(path, encoding="utf-8") as file:
                for line in file:
                    palabra = line.strip().lower()
                    if palabra and ER_PALABRA_BASICA.match(palabra):
                        dic.add(palabra)
    
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{path}'")
        return set()
    except Exception as e:
        print(f"Error cargando diccionario: {e}")
        return set()
    
    return dic


def procesar_fila_csv(fila, diccionario):
    """
    Procesa una fila del CSV según el formato esperado.
    Formato: Número, Frecuencia, Alfabético
    """
    if not fila:
        return
    
    for celda in fila:
        palabra = celda.strip().lower()
        if palabra and ER_PALABRA_BASICA.match(palabra):
            diccionario.add(palabra)


def tokenizar_texto(texto):
    """
    Convierte el texto a minúsculas y lo separa en tokens.
    Respetando el proceso de tokenización descrito en el proyecto.
    """
    texto = texto.lower()
    texto = texto.replace("\n", " ").replace("\r", " ").replace("\t", " ")
    
    tokens = TOKENIZER.findall(texto)
    
    tokens_filtrados = []
    for token in tokens:
        token_limpio = token.strip()
        if token_limpio:
            tokens_filtrados.append(token_limpio)
    
    return tokens_filtrados


def clasificar_token(token, diccionario):
    """
    Clasifica un token según las reglas especificadas en el proyecto.
    Sigue exactamente el orden: Diccionario → Puntuación → Dígito → Error
    """
    if token in diccionario:
        return ("PALABRA_VALIDA_ESPANOL", token)
    
    if ER_PUNTUACION.match(token):
        return ("PUNTUACION", token)
    
    if ER_DIGITO.match(token):
        return ("DIGITO", token)
    
    if ER_PALABRA_BASICA.match(token):
        return ("ERROR_ORTOGRAFICO", token)
    
    return ("ERROR_ORTOGRAFICO", token)


def analizar_texto(path_texto, diccionario):
    """
    Lee un archivo de texto, lo tokeniza y clasifica cada token.
    Implementa el bucle de validación descrito en el proyecto.
    """
    try:
        with open(path_texto, encoding="utf-8") as file:
            contenido = file.read()
        
        tokens = tokenizar_texto(contenido)
        resultados = []
        
        # Bucle de validación sobre cada token
        for token in tokens:
            resultado = clasificar_token(token, diccionario)
            resultados.append(resultado)
        
        return resultados
    
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{path_texto}'")
        return []
    except Exception as e:
        print(f"Error analizando texto: {e}")
        return []


def escribir_salida(path_salida, resultados):
    """
    Escribe los tokens clasificados en un archivo de salida.
    Formato exacto solicitado: Token<TAB>Lexema
    """
    try:
        with open(path_salida, "w", encoding="utf-8") as file:
            # Escribir encabezado
            file.write("Token\tLexema\n")
            
            # Escribir cada resultado
            for tipo, lexema in resultados:
                file.write(f"{tipo}\t{lexema}\n")
        
        return True
    
    except Exception as e:
        print(f"Error escribiendo salida: {e}")
        return False
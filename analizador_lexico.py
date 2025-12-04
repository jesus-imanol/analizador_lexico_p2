"""
Analizador Léxico para Palabras Válidas en Español
Universidad Politécnica de Chiapas
Lenguajes y Autómatas - Cuatrimestre 7
Práctica 2

Este programa implementa un analizador léxico que:
1. Carga un diccionario de palabras válidas en español
2. Analiza un texto de entrada
3. Clasifica cada token como: PALABRA_VALIDA_ESPANOL, PUNTUACION, DIGITO o ERROR_ORTOGRAFICO
"""

import re
import unicodedata


class AnalizadorLexico:
    """
    Clase principal del analizador léxico que simula la primera fase
    del análisis léxico para el idioma español.
    """
    
    def __init__(self, archivo_diccionario):
        """
        Inicializa el analizador léxico cargando el diccionario.
        
        Args:
            archivo_diccionario: Ruta del archivo con el diccionario de palabras válidas
        """
        self.diccionario = self.cargar_diccionario(archivo_diccionario)
        
        # Definición de Expresiones Regulares según especificación
        # ER_PALABRA_BASICA: letras minúsculas del alfabeto español (a-z, ñ, vocales acentuadas)
        self.ER_PALABRA_BASICA = re.compile(r'^[a-záéíóúñü]+$', re.IGNORECASE)
        
        # ER_PUNTUACION: signos comunes (. , ; : ¿ ? ¡ ! ( ) [ ] { })
        self.ER_PUNTUACION = re.compile(r'^[.,;:¿?¡!()\[\]{}]$')
        
        # ER_DIGITO: cualquier número
        self.ER_DIGITO = re.compile(r'^\d+$')
    
    def cargar_diccionario(self, archivo_diccionario):
        """
        Carga el diccionario desde un archivo CSV y lo almacena en un HashSet (conjunto).
        
        Utiliza un HashSet para búsqueda en tiempo constante O(1).
        
        Args:
            archivo_diccionario: Ruta del archivo CSV con palabras válidas
            
        Returns:
            set: Conjunto (HashSet) con todas las palabras del diccionario
        """
        diccionario = set()
        
        try:
            with open(archivo_diccionario, 'r', encoding='utf-8') as archivo:
                # Saltar la primera línea (encabezados)
                next(archivo)
                
                for linea in archivo:
                    # El CSV tiene formato: Número,Frecuencia,Alfabético
                    # Tomamos las columnas Frecuencia y Alfabético
                    partes = linea.strip().split(',')
                    if len(partes) >= 3:
                        # Agregar palabra de la columna "Frecuencia" (índice 1)
                        if partes[1]:
                            diccionario.add(partes[1].lower())
                        # Agregar palabra de la columna "Alfabético" (índice 2)
                        if partes[2]:
                            diccionario.add(partes[2].lower())
            
            print(f"✓ Diccionario cargado exitosamente: {len(diccionario)} palabras")
            
        except FileNotFoundError:
            print(f"✗ Error: No se encontró el archivo {archivo_diccionario}")
            
        return diccionario
    
    def normalizar_texto(self, texto):
        """
        Normaliza el texto de entrada a minúsculas manteniendo acentos y ñ.
        
        Args:
            texto: Texto a normalizar
            
        Returns:
            str: Texto normalizado
        """
        return texto.lower()
    
    def tokenizar(self, texto):
        """
        Divide el texto en tokens (lexemas) separando palabras y puntuación.
        
        Args:
            texto: Texto a tokenizar
            
        Returns:
            list: Lista de tokens extraídos del texto
        """
        # Patrón que separa palabras, números y signos de puntuación
        # Mantiene las palabras con acentos y ñ, números, y signos de puntuación
        patron = r'[a-záéíóúñü]+|\d+|[.,;:¿?¡!()\[\]{}]'
        tokens = re.findall(patron, texto, re.IGNORECASE)
        return tokens
    
    def clasificar_token(self, token):
        """
        Clasifica un token según las reglas léxicas definidas.
        
        Proceso de clasificación (AFD simulado):
        1. Verifica si existe en el diccionario → PALABRA_VALIDA_ESPANOL
        2. Verifica si es puntuación → PUNTUACION
        3. Verifica si es dígito → DIGITO
        4. Si no coincide con ninguno → ERROR_ORTOGRAFICO
        
        Args:
            token: Token a clasificar
            
        Returns:
            str: Tipo de token clasificado
        """
        token_lower = token.lower()
        
        # Paso A: Verificar en diccionario (HashSet - O(1))
        if token_lower in self.diccionario:
            return "PALABRA_VALIDA_ESPANOL"
        
        # Paso B: Verificar si es puntuación
        if self.ER_PUNTUACION.match(token):
            return "PUNTUACION"
        
        # Paso C: Verificar si es dígito
        if self.ER_DIGITO.match(token):
            return "DIGITO"
        
        # Paso D: Si no coincide con ninguno, es error ortográfico
        return "ERROR_ORTOGRAFICO"
    
    def analizar_texto(self, texto):
        """
        Función principal que realiza el análisis léxico completo.
        
        Args:
            texto: Texto a analizar
            
        Returns:
            list: Lista de tuplas (tipo_token, lexema)
        """
        # Preprocesamiento: normalizar a minúsculas
        texto_normalizado = self.normalizar_texto(texto)
        
        # Tokenización: separar lexemas
        tokens = self.tokenizar(texto_normalizado)
        
        # Bucle de validación: clasificar cada token
        resultados = []
        for token in tokens:
            tipo_token = self.clasificar_token(token)
            resultados.append((tipo_token, token))
        
        return resultados
    
    def guardar_resultados(self, resultados, archivo_salida):
        """
        Guarda los resultados del análisis en un archivo de texto.
        
        Args:
            resultados: Lista de tuplas (tipo_token, lexema)
            archivo_salida: Ruta del archivo de salida
        """
        try:
            with open(archivo_salida, 'w', encoding='utf-8') as archivo:
                archivo.write("=" * 60 + "\n")
                archivo.write("ANÁLISIS LÉXICO - TOKENS IDENTIFICADOS\n")
                archivo.write("=" * 60 + "\n\n")
                archivo.write(f"{'TIPO DE TOKEN':<30} {'LEXEMA':<20}\n")
                archivo.write("-" * 60 + "\n")
                
                for tipo_token, lexema in resultados:
                    archivo.write(f"{tipo_token:<30} {lexema:<20}\n")
                
                archivo.write("\n" + "=" * 60 + "\n")
                
                # Estadísticas
                total_tokens = len(resultados)
                palabras_validas = sum(1 for t, _ in resultados if t == "PALABRA_VALIDA_ESPANOL")
                errores = sum(1 for t, _ in resultados if t == "ERROR_ORTOGRAFICO")
                digitos = sum(1 for t, _ in resultados if t == "DIGITO")
                puntuacion = sum(1 for t, _ in resultados if t == "PUNTUACION")
                
                archivo.write("ESTADÍSTICAS:\n")
                archivo.write(f"  Total de tokens: {total_tokens}\n")
                archivo.write(f"  Palabras válidas: {palabras_validas}\n")
                archivo.write(f"  Errores ortográficos: {errores}\n")
                archivo.write(f"  Dígitos: {digitos}\n")
                archivo.write(f"  Puntuación: {puntuacion}\n")
                archivo.write("=" * 60 + "\n")
            
            print(f"✓ Resultados guardados en: {archivo_salida}")
            
        except Exception as e:
            print(f"✗ Error al guardar resultados: {e}")
    
    def mostrar_resultados(self, resultados):
        """
        Muestra los resultados del análisis en consola.
        
        Args:
            resultados: Lista de tuplas (tipo_token, lexema)
        """
        print("\n" + "=" * 60)
        print("ANÁLISIS LÉXICO - TOKENS IDENTIFICADOS")
        print("=" * 60 + "\n")
        print(f"{'TIPO DE TOKEN':<30} {'LEXEMA':<20}")
        print("-" * 60)
        
        for tipo_token, lexema in resultados:
            print(f"{tipo_token:<30} {lexema:<20}")
        
        print("\n" + "=" * 60)
        
        # Estadísticas
        total_tokens = len(resultados)
        palabras_validas = sum(1 for t, _ in resultados if t == "PALABRA_VALIDA_ESPANOL")
        errores = sum(1 for t, _ in resultados if t == "ERROR_ORTOGRAFICO")
        digitos = sum(1 for t, _ in resultados if t == "DIGITO")
        puntuacion = sum(1 for t, _ in resultados if t == "PUNTUACION")
        
        print("ESTADÍSTICAS:")
        print(f"  Total de tokens: {total_tokens}")
        print(f"  Palabras válidas: {palabras_validas}")
        print(f"  Errores ortográficos: {errores}")
        print(f"  Dígitos: {digitos}")
        print(f"  Puntuación: {puntuacion}")
        print("=" * 60 + "\n")


def main():
    """
    Función principal del programa.
    """
    print("\n" + "=" * 60)
    print("ANALIZADOR LÉXICO PARA ESPAÑOL")
    print("Universidad Politécnica de Chiapas")
    print("Lenguajes y Autómatas - Práctica 2")
    print("=" * 60 + "\n")
    
    # Archivos de entrada y salida
    archivo_diccionario = "las-mil-palabras-mas-frecuentes.csv"
    archivo_entrada = "texto_entrada.txt"
    archivo_salida = "tokens_salida.txt"
    
    # Crear instancia del analizador léxico
    analizador = AnalizadorLexico(archivo_diccionario)
    
    # Leer texto de entrada
    try:
        with open(archivo_entrada, 'r', encoding='utf-8') as archivo:
            texto_entrada = archivo.read()
        
        print(f"✓ Texto de entrada cargado desde: {archivo_entrada}")
        print(f"  Contenido: \"{texto_entrada.strip()}\"\n")
        
        # Realizar análisis léxico
        print("Analizando texto...")
        resultados = analizador.analizar_texto(texto_entrada)
        
        # Mostrar resultados en consola
        analizador.mostrar_resultados(resultados)
        
        # Guardar resultados en archivo
        analizador.guardar_resultados(resultados, archivo_salida)
        
        print("\n✓ Análisis completado exitosamente")
        
    except FileNotFoundError:
        print(f"✗ Error: No se encontró el archivo {archivo_entrada}")
    except Exception as e:
        print(f"✗ Error durante el análisis: {e}")


if __name__ == "__main__":
    main()

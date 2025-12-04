# Analizador Léxico para Palabras Válidas en Español

**Universidad Politécnica de Chiapas**  
**Lenguajes y Autómatas - Cuatrimestre 7**  
**Práctica 2**

## 📋 Descripción

Este proyecto implementa un analizador léxico que simula la primera fase del análisis sintáctico para el idioma español. El programa es capaz de:

- Tokenizar texto en español
- Validar palabras contra un diccionario de más de 900 palabras
- Identificar signos de puntuación
- Reconocer dígitos numéricos
- Detectar errores ortográficos

## 🎯 Objetivo

Desarrollar un programa que simule la primera fase del análisis léxico para un idioma natural (español), utilizando una base de datos de palabras válidas y reglas específicas para identificar, clasificar y manejar errores en un texto de entrada.

## 📁 Estructura del Proyecto

```
proyecto_2/
│
├── venv/                           # Entorno virtual de Python
├── analizador_lexico.py            # Programa principal
├── diccionario_espanol.txt         # Base de datos de 942 palabras válidas
├── texto_entrada.txt               # Texto de prueba
├── tokens_salida.txt               # Resultados del análisis
└── README.md                       # Este archivo
```

## 🔧 Instalación y Configuración

### Requisitos Previos
- Python 3.7 o superior

### Configuración del Entorno Virtual

```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual (Windows)
venv\Scripts\activate

# Activar entorno virtual (Linux/Mac)
source venv/bin/activate
```

**Nota:** Este proyecto no requiere dependencias externas, solo usa la biblioteca estándar de Python.

## 🚀 Uso

### Ejecución del Programa

```bash
python analizador_lexico.py
```

El programa:
1. Carga el diccionario de palabras válidas
2. Lee el archivo `texto_entrada.txt`
3. Analiza y clasifica cada token
4. Muestra los resultados en consola
5. Guarda los resultados en `tokens_salida.txt`

### Personalizar el Texto de Entrada

Edita el archivo `texto_entrada.txt` con el texto que deseas analizar.

## 📊 Tipos de Tokens

El analizador clasifica los tokens en 4 categorías:

| Tipo de Token | Descripción | Ejemplo |
|--------------|-------------|---------|
| `PALABRA_VALIDA_ESPANOL` | Palabra que existe en el diccionario | el, perro, computadoras |
| `ERROR_ORTOGRAFICO` | Palabra no encontrada en el diccionario | corrio, kasa, veses |
| `DIGITO` | Números | 3, 42, 2025 |
| `PUNTUACION` | Signos de puntuación | . , ; : ¿ ? ¡ ! |

## 🔍 Expresiones Regulares Utilizadas

### 1. ER_PALABRA_BASICA
```python
r'^[a-záéíóúñü]+$'
```
- Coincide con letras del alfabeto español
- Incluye: ñ, vocales acentuadas (á, é, í, ó, ú), ü

### 2. ER_PUNTUACION
```python
r'^[.,;:¿?¡!]$'
```
- Coincide con signos de puntuación comunes
- Incluye signos de apertura en español (¿, ¡)

### 3. ER_DIGITO
```python
r'^\d+$'
```
- Coincide con uno o más dígitos numéricos

## ⚙️ Funcionamiento Interno

### Estructura de Datos: HashSet

El diccionario se almacena en un **HashSet** (conjunto de Python) que permite:
- **Búsqueda en tiempo constante O(1)**
- Uso eficiente de memoria
- Operaciones rápidas de pertenencia

```python
# Ejemplo de búsqueda
if palabra in self.diccionario:  # O(1)
    return "PALABRA_VALIDA_ESPANOL"
```

### Proceso de Clasificación (Simulación de AFD)

El programa simula un Autómata Finito Determinista (AFD) con el siguiente algoritmo:

```
1. ¿Existe en el diccionario? → PALABRA_VALIDA_ESPANOL
2. ¿Coincide con ER_PUNTUACION? → PUNTUACION
3. ¿Coincide con ER_DIGITO? → DIGITO
4. Si no coincide con ninguno → ERROR_ORTOGRAFICO
```

## 📈 Ejemplo de Salida

### Texto de Entrada
```
El perro corrio 3 veses acia la kasa. ¿tenemos computadoras?
```

### Tokens Identificados

```
TIPO DE TOKEN                  LEXEMA
------------------------------------------------------------
PALABRA_VALIDA_ESPANOL         el
PALABRA_VALIDA_ESPANOL         perro
ERROR_ORTOGRAFICO              corrio
DIGITO                         3
ERROR_ORTOGRAFICO              veses
ERROR_ORTOGRAFICO              acia
PALABRA_VALIDA_ESPANOL         la
ERROR_ORTOGRAFICO              kasa
PUNTUACION                     .
PUNTUACION                     ¿
PALABRA_VALIDA_ESPANOL         tenemos
PALABRA_VALIDA_ESPANOL         computadoras
PUNTUACION                     ?
```

### Estadísticas
- Total de tokens: 13
- Palabras válidas: 5
- Errores ortográficos: 4
- Dígitos: 1
- Puntuación: 3

## 🎓 Conceptos Implementados

### 1. Tokenización
División del texto en unidades lógicas (palabras, números, signos de puntuación)

### 2. Expresiones Regulares
Patrones para identificar palabras españolas y caracteres especiales (ñ, acentos)

### 3. Eficiencia de Búsqueda
Uso de HashSet para consultas rápidas del diccionario

### 4. Análisis Léxico
Primera fase del proceso de compilación/interpretación de lenguajes

## 📚 Diccionario

El archivo `diccionario_espanol.txt` contiene **942 palabras** comunes del español, incluyendo:
- Artículos (el, la, los, las)
- Pronombres (yo, tú, él, nosotros)
- Verbos conjugados (es, están, hacer, poder)
- Sustantivos comunes (perro, casa, computadora)
- Adjetivos (grande, pequeño, nuevo)
- Preposiciones (de, a, en, con)
- Y muchas más...

## 🔄 Extensiones Posibles

1. **Sugerencias de corrección**: Implementar algoritmo de distancia de Levenshtein
2. **Análisis sintáctico**: Identificar partes de la oración
3. **Diccionario expandido**: Agregar más palabras y formas verbales
4. **Análisis de frecuencias**: Estadísticas de uso de palabras
5. **Interfaz gráfica**: GUI para análisis interactivo

## 📝 Notas de Implementación

- El programa es **case-insensitive** (no distingue mayúsculas/minúsculas)
- Los acentos se preservan durante el análisis
- La ñ y caracteres especiales del español son soportados
- El tokenizador mantiene la puntuación como tokens separados

## 🎯 Justificación Técnica

### ¿Por qué HashSet?

Un HashSet (conjunto) es la estructura de datos ideal para este proyecto porque:

1. **Tiempo de búsqueda O(1)**: Acceso casi instantáneo a cualquier palabra
2. **Sin duplicados**: Garantiza que cada palabra aparezca solo una vez
3. **Eficiencia de memoria**: Optimizado para almacenar grandes cantidades de datos
4. **Operaciones rápidas**: `in` operator es extremadamente eficiente

Comparación con otras estructuras:

| Estructura | Búsqueda | Inserción | Memoria |
|-----------|----------|-----------|---------|
| HashSet | O(1) | O(1) | Óptima |
| Lista | O(n) | O(1) | Desperdiciada |
| Árbol | O(log n) | O(log n) | Mayor overhead |

## 👨‍💻 Autor

Universidad Politécnica de Chiapas  
IDS - Cuatrimestre 7  
Lenguajes y Autómatas

## 📅 Fecha de Entrega

5 de diciembre de 2025

## 📄 Licencia

Este proyecto es con fines educativos para la Universidad Politécnica de Chiapas.

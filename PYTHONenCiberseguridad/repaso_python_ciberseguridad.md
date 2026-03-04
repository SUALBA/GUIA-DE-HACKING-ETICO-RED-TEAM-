# 📘 Repaso Completo de : Python Básico + Relación con Ciberseguridad

## 🧠 Conceptos y Prácticas Vistas

### 1. `print()` y uso de comas
- Las comas dentro del `print()` separan argumentos y **agregan un espacio automático** entre ellos.
- Ejemplo: `print("Hola", "mundo")` → `Hola mundo`

### 2. Formato de cadenas (`%`, `.format()`, f-strings)
- `%d` se usaba antes, como en C: `"Número: %d" % 5`
- `.format()`: `"Los números son {} y {}".format(5, 10)`
- Con nombre: `"Los números son {a} y {b}".format(a=5, b=10)`
- `f-string`: `f"Los números son {a} y {b}"` (más moderno, desde Python 3.6)
- ➕ En Ciberseguridad: ayuda a generar salidas controladas, logs personalizados, manipulación de comandos para automatizar tareas.

### 3. Slicing y subíndices
- `x[0:2]` devuelve caracteres de índice 0 hasta 1 (el 2 no se incluye).
- `x[-2:-1]`: empieza desde el final.
- `x[::3]`: usa un **salto de 3**.
- 🔐 En Ciberseguridad: el slicing permite analizar logs, parsear payloads, leer datos binarios o extraer patrones.

### 4. Métodos de cadenas
- `.capitalize()`, `.lower()`, `.upper()`, `.swapcase()`, `.strip()`
- `.isalnum()`, `.isalpha()`, `.isnumeric()`, `.isascii()`
- ➕ Muy usados para validar entradas de usuarios, analizar comandos, sanitizar inputs y prevenir inyecciones.

### 5. Tipos de datos: `str`, `int`, `float`, `list`, `tuple`
- Listas: mutables → se pueden cambiar.
- Tuplas: inmutables → no se pueden modificar.
- Ejemplo de lista: `x = [1, 2, 3]`
- Ejemplo de tupla: `x = (1, 2, 3)`
- 🔐 Muy útil para estructurar datos extraídos de logs, API responses, resultados de scans, etc.

### 6. `len()`, `ord()`, `chr()`
- `len(cadena)` → longitud.
- `ord("A")` → código ASCII (65).
- `chr(65)` → carácter correspondiente ("A").
- 💡 En Ciberseguridad: conversión entre texto y valores numéricos (uso frecuente en encoding/decoding, fuerza bruta, análisis de payloads).

### 7. Operaciones y overflow
- `2 ** 5` → exponenciación (32).
- `2 ** 110000...` → provoca **overflow virtual** o consumo excesivo de memoria/CPU.
- ⚠️ Python no lanza error de overflow, pero el sistema puede **matar el proceso** (exit code -9).
- 🔥 En Red Team puedes provocar fallos de denegación de servicio simulando estos casos para test de stress controlado.

### 8. `strip()` y limpieza de strings
- `.strip()` elimina espacios en blanco iniciales y finales.
- Muy útil al procesar datos de entrada, respuestas de sockets o líneas leídas de archivos/logs.

### 9. `if __name__ == "__main__"`
- Asegura que ese bloque solo se ejecute cuando se ejecuta el script directamente.
- Fundamental en scripts y herramientas usadas en hacking ético/red team tools.

### 10. `multiprocessing`
- Permite lanzar **procesos en paralelo**.
- Ejemplo: `multiprocessing.cpu_count()` para saber cuántos núcleos hay.
- `multiprocessing.Process(target=func).start()` para ejecutarlos.
- 💻 Utilidad en Ciberseguridad:
    - Ejecutar escaneos simultáneos
    - Ataques de fuerza bruta distribuidos
    - Stress tests a servicios críticos
    - Automatización de tareas paralelas

---

## 🔍 Relación con Ciberseguridad (Red Team)

| Concepto Python         | Aplicación en Ciberseguridad                      |
|-------------------------|---------------------------------------------------|
| Formato de cadenas      | Generación dinámica de payloads, comandos         |
| Métodos de string       | Sanitización, análisis de logs, detección de errores |
| Slicing                 | Extracción de partes de datos, parsing de respuestas |
| Validaciones `.is*()`   | Prevención de inputs inválidos en scripts o exploits |
| `multiprocessing`       | Stress testing, fuerza bruta, escaneos paralelos  |
| `__name__ == "__main__"`| Creación modular de herramientas                  |

---

## 🧠 Recomendación para repasar estos conceptos:

1. Entiende bien cómo funcionan los slices: `x[start:stop:step]`
2. Memoriza los principales métodos de strings: `.upper()`, `.isnumeric()`, etc.
3. Comprende cómo y cuándo usar `f-strings`, `.format()` y `%`.
4. Prepárate para reconocer cómo se construyen listas y tuplas.
5. No olvides qué es `multiprocessing` y cómo usarlo con `cpu_count()` y `.start()`.

---

## ✨ ¡Ánimo!

Dominar estos fundamentos te servirá también para escribir tus propios scripts de hacking ético, análisis forense, automatización y más.
***
>© 2026 [sualba.dev] Todos los derechos reservados
Este material forma parte de mi portfolio profesional y ha sido desarrollado como parte de mi formación en ciberseguridad.
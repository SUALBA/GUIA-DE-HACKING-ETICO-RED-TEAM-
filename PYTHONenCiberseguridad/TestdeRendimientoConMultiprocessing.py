import multiprocessing
import time

def trabajo_intenso(n=10_000_000):
    x = 0
    for i in range(n):
        x += i ** 2
    return x

def medir_proceso():
    inicio = time.time()
    trabajo_intenso()
    fin = time.time()
    return fin - inicio

def prueba_multiprocesos():
    procesos = []
    tiempos = []

    print(f"Ejecutando con {multiprocessing.cpu_count()} núcleos...")

    inicio_total = time.time()

    for _ in range(multiprocessing.cpu_count()):
        p = multiprocessing.Process(target=trabajo_intenso)
        procesos.append(p)
        p.start()

    for p in procesos:
        p.join()

    fin_total = time.time()

    print(f"\nTiempo total con multiprocessing: {round(fin_total - inicio_total, 2)} segundos")

if __name__ == "__main__":
    print("⏱ Medición en 1 solo proceso:")
    tiempo = medir_proceso()
    print(f"Tiempo en 1 proceso: {round(tiempo, 2)} segundos\n")

    print("🧪 Medición con múltiples procesos:")
    prueba_multiprocesos()


# ¿Qué hace este test?

# Define un trabajo pesado (trabajo_intenso) que suma potencias de muchos números.

# Lo mide con:

# Un solo proceso (medir_proceso)

# Todos los núcleos disponibles (multiprocessing.cpu_count()).

# Compara los tiempos.

#🛡️ Ventajas sobre el código original:

# No quema la CPU infinitamente (while True:), lo cual es peligroso.

# Mide el tiempo real.

# Puede reutilizarse con otros algoritmos (solo cambia trabajo_intenso()).

# No requiere cerrar el ordenador porque se calentó 😅  ''' 
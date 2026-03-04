import multiprocessing
import time

def quemar_cpu_limited(segundos=5):
    fin = time.time() + segundos
    while time.time() < fin:
        x = 0
        for i in range(10_000):
            x += i ** 2

if __name__ == "__main__":
    print(f"Ejecutando test de carga durante 5 segundos por núcleo...")
    procesos = []

    for _ in range(multiprocessing.cpu_count()):
        p = multiprocessing.Process(target=quemar_cpu_limited)
        procesos.append(p)
        p.start()

    for p in procesos:
        p.join()

    print("✅ Test de carga finalizado.")
 

# Este codigo satura la cpu simulando carga, pero de forma segura.
# Los tests de carga deben estar limitados y justificados.
# Un while True sin control es peligroso.
#  Refactorizar un código agresivo puede convertirlo en una herramienta útil.

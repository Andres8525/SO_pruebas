import time

cache = {}

def leer_archivo(nombre):
    if nombre in cache:
        print(" Leyendo desde CACHE (RAM)")
        return cache[nombre]
    else:
        print(" Leyendo desde DISCO")
        with open(nombre, "r", encoding="utf-8") as f:
            data = f.read()
            cache[nombre] = data
            return data

archivo = "archivo_grande.txt"

# Primera lectura (DISCO)
inicio = time.time()
leer_archivo(archivo)
fin = time.time()
print(f"Tiempo DISCO: {fin - inicio:.4f} segundos\n")

# Segunda lectura (CACHE)
inicio = time.time()
leer_archivo(archivo)
fin = time.time()
print(f"Tiempo CACHE: {fin - inicio:.4f} segundos")
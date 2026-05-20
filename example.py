# Validación de datos - Registro de usuario

import re

def validar_nombre(n):
    return bool(re.fullmatch(r"[A-Za-záéíóúñÑ ]+", n.strip())) and n.strip() != ""

def validar_edad(e):
    return e.strip().isdigit() and 1 <= int(e) <= 120

def validar_correo(c):
    return bool(re.match(r"^[\w\.-]+@[\w\.-]+\.\w{2,}$", c.strip()))

def validar_contrasena(p):
    return (len(p) >= 8 and re.search(r"[A-Z]", p)
            and re.search(r"\d", p) and re.search(r"[!@#$%^&*]", p))

# principal
campos = [
    ("Nombre    : ", validar_nombre),
    ("Edad      : ", validar_edad),
    ("Correo    : ", validar_correo),
    ("Contraseña: ", validar_contrasena),
]

datos = {}
for etiqueta, validar in campos:
    while True:
        valor = input(etiqueta)
        if validar(valor):
            datos[etiqueta.strip()] = valor.strip()
            break
        print(" Dato inválido, intenta de nuevo.\n")

print("\n Registro exitoso:", datos)# version 2

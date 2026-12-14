
# Universidad ECOTEC
# Carrera: Ingeniería en Redes Inteligentes y Ciberseguridad
# Asignatura: Programación I
# Actividad Integradora 1
# Autor: Jonathan Cárdenas
# Proyecto: Sistema de nómina en Python

# Encabezado del programa
print("=" * 50)
print("           SISTEMA DE NÓMINA MENSUAL")
print("=" * 50)

# Ingreso de datos personales del empleado
nombre = input("Nombre del empleado: ").strip().title()
cedula = input("Número de cédula: ").strip()
cargo = input("Cargo del empleado: ").strip()

# Mostrar los datos ingresados
print("\nDATOS DEL EMPLEADO")
print(f"Nombre: {nombre}")
print(f"Cédula: {cedula}")
print(f"Cargo: {cargo}")

# Universidad ECOTEC
# Carrera: Ingeniería en Redes Inteligentes y Ciberseguridad
# Asignatura: Programación I
# Actividad Integradora 1
# Autor: Jonathan Cárdenas
# Proyecto: Sistema de nómina en Python
# Versión: 1.0

# Encabezado del programa
print("=" * 60)
print("SISTEMA DE NÓMINA MENSUAL".center(60))
print("=" * 60)

# Ingreso y validación del nombre
while True:
    nombre = input("Nombre del empleado: ").strip().title()

    if nombre != "":
        break
    else:
        print("Error: el nombre no puede estar vacío.")

# Ingreso y validación de la cédula ecuatoriana
while True:

    cedula = input("Número de cédula: ").strip()

    # Validar longitud y caracteres numéricos
    if len(cedula) != 10 or not cedula.isascii() or not cedula.isdigit():
        print("Error: la cédula debe contener 10 números.")
        continue

    provincia = int(cedula[0:2])
    tercer_digito = int(cedula[2])

    # Validar el código de provincia
    if not (1 <= provincia <= 24 or provincia == 30):
        print("Error: código de provincia incorrecto.")
        continue

    # Validar el tercer dígito
    if tercer_digito >= 6:
        print("Error: tercer dígito incorrecto.")
        continue

    # Coeficientes para calcular el dígito verificador
    coeficientes = [2, 1, 2, 1, 2, 1, 2, 1, 2]
    suma = 0

    # Multiplicar los primeros nueve dígitos
    for i in range(9):
        producto = int(cedula[i]) * coeficientes[i]

        if producto > 9:
            producto -= 9

        suma += producto

    # Calcular el dígito verificador
    residuo = suma % 10

    if residuo == 0:
        digito_verificador = 0
    else:
        digito_verificador = 10 - residuo

    # Comparar con el último dígito de la cédula
    if digito_verificador == int(cedula[9]):
        print("Cédula válida.")
        break
    else:
        print("Error: dígito verificador incorrecto.")

# Ingreso y validación del cargo
while True:
    cargo = input("Cargo del empleado: ").strip()

    if cargo != "":
        break
    else:
        print("Error: el cargo no puede estar vacío.")

# Ingreso de datos económicos
print("\nINGRESO DE DATOS ECONÓMICOS")
print("-" * 60)

# Validación del sueldo base
while True:
    try:
        sueldo_base = float(input("Sueldo base mensual: $ "))

        if 0 < sueldo_base < float("inf"):
            break
        else:
            print("Error: ingrese un sueldo válido mayor que cero.")

    except ValueError:
        print("Error: debe ingresar un valor numérico.")

# Validación de las horas extra
while True:
    try:
        horas_extra = int(input("Horas extra trabajadas: "))

        if 0 <= horas_extra <= 60:
            break
        else:
            print("Error: las horas extra deben estar entre 0 y 60.")

    except ValueError:
        print("Error: debe ingresar un número entero.")

# Validación del bono adicional
while True:
    try:
        bono = float(input("Bono adicional: $ "))

        if 0 <= bono < float("inf"):
            break
        else:
            print("Error: ingrese un bono válido no negativo.")

    except ValueError:
        print("Error: debe ingresar un valor numérico.")

# Cálculo de ingresos
valor_hora = sueldo_base / 240
pago_horas_extra = horas_extra * valor_hora * 1.5
total_ingresos = sueldo_base + pago_horas_extra + bono

# Validación de anticipos o préstamos
while True:
    try:
        anticipos = float(input("Anticipos o préstamos: $ "))

        if not (0 <= anticipos < float("inf")):
            print("Error: ingrese un anticipo válido no negativo.")

        elif anticipos > total_ingresos:
            print("Error: los anticipos no pueden superar los ingresos.")
            print(f"Total de ingresos: $ {total_ingresos:.2f}")

        else:
            break

    except ValueError:
        print("Error: debe ingresar un valor numérico.")

# Cálculo de descuentos
aporte_iess = total_ingresos * 0.0945
total_descuentos = aporte_iess + anticipos

# Cálculo del sueldo neto
sueldo_neto = total_ingresos - total_descuentos

# Clasificación salarial
if sueldo_neto < 500:
    rango = "Bajo"
elif sueldo_neto <= 1000:
    rango = "Medio"
else:
    rango = "Alto"

# Generación del recibo de nómina
print("\n" + "=" * 60)
print("ROL DE PAGOS MENSUAL".center(60))
print("=" * 60)

# Datos del empleado
print(f"Nombre:       {nombre}")
print(f"Cédula:       {cedula}")
print(f"Cargo:        {cargo}")

# Detalle de ingresos
print("\nINGRESOS")
print("-" * 60)

print(f"{'Sueldo base:':<45} $ {sueldo_base:>12.2f}")
print(f"{'Valor por hora:':<45} $ {valor_hora:>12.2f}")
print(f"{'Horas extra trabajadas:':<47} {horas_extra:>12}")
print(f"{'Pago de horas extra:':<45} $ {pago_horas_extra:>12.2f}")
print(f"{'Bono adicional:':<45} $ {bono:>12.2f}")

print("-" * 60)
print(f"{'TOTAL INGRESOS:':<45} $ {total_ingresos:>12.2f}")

# Detalle de descuentos
print("\nDESCUENTOS")
print("-" * 60)

print(f"{'Aporte IESS (9.45%):':<45} $ {aporte_iess:>12.2f}")
print(f"{'Anticipos o préstamos:':<45} $ {anticipos:>12.2f}")

print("-" * 60)
print(f"{'TOTAL DESCUENTOS:':<45} $ {total_descuentos:>12.2f}")

# Presentación del resultado final
print("=" * 60)
print(f"{'SUELDO NETO A RECIBIR:':<45} $ {sueldo_neto:>12.2f}")
print(f"{'RANGO SALARIAL:':<47} {rango.upper():>12}")
print("=" * 60)

# Mensaje de finalización
print("\nGracias por utilizar el sistema de nómina.")

# Mantener abierta la ventana del programa
input("Presione Enter para salir...")

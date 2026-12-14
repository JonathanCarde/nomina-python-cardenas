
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

# Validación de la cédula ecuatoriana
cedula_valida = False

# Validar longitud y caracteres numéricos
if len(cedula) != 10 or not cedula.isascii() or not cedula.isdigit():
    print("Error: la cédula debe contener 10 números.")

else:
    provincia = int(cedula[0:2])
    tercer_digito = int(cedula[2])

    # Validar el código de provincia
    if not (1 <= provincia <= 24 or provincia == 30):
        print("Error: código de provincia incorrecto.")

    # Validar el tercer dígito
    elif tercer_digito >= 6:
        print("Error: tercer dígito incorrecto.")

    else:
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
            cedula_valida = True
            print("Cédula válida.")
        else:
            print("Error: dígito verificador incorrecto.")

# Continuar únicamente si la cédula es válida
if cedula_valida:
    cargo = input("Cargo del empleado: ").strip()

    # Ingreso de datos económicos
    print("\nINGRESO DE DATOS ECONÓMICOS")
    print("-" * 50)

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

    # Mostrar los datos del empleado
    print("\n" + "=" * 50)
    print("           DATOS DEL EMPLEADO")
    print("=" * 50)

    print(f"Nombre: {nombre}")
    print(f"Cédula: {cedula}")
    print(f"Cargo: {cargo}")

    # Mostrar los ingresos
    print("\nDETALLE DE INGRESOS")
    print("-" * 50)

    print(f"Sueldo base: $ {sueldo_base:.2f}")
    print(f"Valor por hora: $ {valor_hora:.2f}")
    print(f"Horas extra trabajadas: {horas_extra}")
    print(f"Pago de horas extra: $ {pago_horas_extra:.2f}")
    print(f"Bono adicional: $ {bono:.2f}")
    print(f"Total de ingresos: $ {total_ingresos:.2f}")

    # Mostrar los descuentos
    print("\nDETALLE DE DESCUENTOS")
    print("-" * 50)

    print(f"Aporte IESS (9.45%): $ {aporte_iess:.2f}")
    print(f"Anticipos o préstamos: $ {anticipos:.2f}")
    print(f"Total de descuentos: $ {total_descuentos:.2f}")

    # Mostrar el sueldo neto y rango salarial
    print("\n" + "=" * 50)
    print(f"SUELDO NETO A RECIBIR: $ {sueldo_neto:.2f}")
    print(f"RANGO SALARIAL: {rango}")
    print("=" * 50)

else:
    print("No se puede continuar con el proceso de nómina.")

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

    sueldo_base = float(input("Sueldo base mensual: $ "))
    horas_extra = int(input("Horas extra trabajadas: "))
    bono = float(input("Bono adicional: $ "))
    anticipos = float(input("Anticipos o préstamos: $ "))

    # Mostrar los datos ingresados
    print("\n" + "=" * 50)
    print("           DATOS DEL EMPLEADO")
    print("=" * 50)

    print(f"Nombre: {nombre}")
    print(f"Cédula: {cedula}")
    print(f"Cargo: {cargo}")

    print("\nDATOS ECONÓMICOS")
    print("-" * 50)

    print(f"Sueldo base: $ {sueldo_base:.2f}")
    print(f"Horas extra: {horas_extra}")
    print(f"Bono adicional: $ {bono:.2f}")
    print(f"Anticipos: $ {anticipos:.2f}")

else:
    print("No se puede continuar con el proceso de nómina.")


# Sistema de Nómina en Python

## Información del proyecto

- Universidad: ECOTEC
- Carrera: Ingeniería en Redes Inteligentes y Ciberseguridad
- Asignatura: Programación I
- Actividad: Integradora 1
- Autor: Jonathan Cárdenas
- Versión: 1.0

## Descripción

El proyecto consiste en un sistema de nómina desarrollado en Python
que permite calcular el rol de pagos mensual de un empleado.

El programa solicita los datos personales y económicos del trabajador,
valida la información ingresada, calcula los ingresos y descuentos,
y presenta un recibo con el sueldo neto y su clasificación salarial.

## Funcionalidades

- Ingreso de datos personales del empleado.
- Validación de la cédula ecuatoriana.
- Validación de campos obligatorios.
- Manejo de errores mediante try/except.
- Cálculo del pago de horas extra.
- Cálculo del aporte personal al IESS del 9.45%.
- Cálculo de ingresos, descuentos y sueldo neto.
- Clasificación salarial en rango bajo, medio y alto.
- Generación del rol de pagos mensual en consola.

## Tecnologías utilizadas

- Python 3.13.10
- Visual Studio Code
- Git
- GitHub
- GitHub Desktop
- PyInstaller 6.22.3

## Instrucciones de ejecución

### Windows

    py nomina.py

### macOS y Linux

    python3 nomina.py

## Generación del ejecutable

Para generar el ejecutable en Windows, utilizar los siguientes comandos:

    py -m pip install pyinstaller
    py -m PyInstaller --onefile nomina.py

El archivo nomina.exe se generará dentro de la carpeta dist.

## Captura del funcionamiento

A continuación, se presenta un ejemplo del rol de pagos generado
por el sistema.

![Recibo de nómina](evidencias/ImagendePruebas.png)

## Trabajo colaborativo

Se enviaron invitaciones a tres compañeros del curso para participar
en el desarrollo y mejoramiento del sistema de nómina.

| Colaborador | Usuario de GitHub | Mejora realizada | Commit |
|---|---|---|---|
| Pendiente de confirmar | gajaramillo-web | Pendiente | Pendiente |
| Pendiente de confirmar | Kcrespo4 | Pendiente | Pendiente |
| Pendiente de confirmar | ricampoverde-cmd | Pendiente | Pendiente |

Las invitaciones se encuentran pendientes de aceptación.
La tabla será actualizada conforme se incorporen las contribuciones.

## Conclusión

El desarrollo de este proyecto permitió aplicar los conocimientos
adquiridos en Programación I, incluyendo variables, tipos de datos,
operadores, estructuras condicionales, ciclos y manejo de errores.

Además, permitió utilizar GitHub como herramienta de control de
versiones y preparar una aplicación ejecutable mediante PyInstaller.

---

Proyecto académico - Universidad ECOTEC - 2026.

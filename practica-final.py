from pickletools import float8
import sys

#Paso 1: Definir el valor actual del euro y dolar con respecto al peso mexicano
tipo_cambio_eur_a_mex = 23.70
tipo_cambio_usd_a_mex = 20.75

#Paso 2: Solicitar al usuario el tipo de conversion (Euro a Mex o Dólar a Mex)
solicitar_tipo_conversion = input("Ingresar la moneda origen para la conversiín (EUR/USD): ")
tipo_conversion = solicitar_tipo_conversion.upper()

if tipo_conversion != "EUR" and tipo_conversion != "USD":
    print("No está disponible este tipo de conversion actualmente")
    sys.exit()

#Paso 3: Solicitar al usuario el monto a convertir
monto_convertir = float(input("Ingrese el monto a convertir: "))

# Paso 4: Realizar la conversion utilizando el tipo de cambio correspondiente
resultado = 0
if tipo_conversion == "EUR":
    resultado = monto_convertir*tipo_cambio_eur_a_mex
    print("El resultado de la conversion de EUR a MEX es: ", resultado)
else:
    resultado = monto_convertir*tipo_cambio_usd_a_mex
    print("El resultado de la conversion de USD a MEX es: ", resultado)
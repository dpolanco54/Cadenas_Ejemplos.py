""""
Elabore un programa que pida el tipo de contrato y calcule la nomina de los empleados y los impuestos
a pagar, bajo las condiciones siguientes:

tipo de contrato Total a pagar 
facturado 5%
nomina 15%
servicio profesional 7%

Entrada               Salida
facturado 1000          50 
nomina                 150
servicio profesional   70
"""

tipo = input("Ingrese el tipo de contrato (facturado, nomina, servicio profesional): ").lower()

total = float(input("Ingrese el total a pagar: "))

if tipo == "facturado":
    impuesto = total * 0.05
elif tipo == "nomina":
    impuesto = total * 0.15
elif tipo == "servicio profesional":
    impuesto = total * 0.07
else:
    print("Tipo de contrato no válido.")
    exit()

pago_neto = total - impuesto

print("Impuesto a pagar: Q", impuesto)
print("Pago neto: Q", pago_neto)

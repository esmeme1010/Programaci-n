def pedir_numero(mensaje, tipo=float):
    while True:
        try:
            valor = tipo(input(mensaje))
            if valor < 0:
                print("Error: el número no puede ser negativo.")
                continue
            return valor
        except ValueError:
            print("Error: escribe solo números, sin letras ni símbolos.")

prestamo = pedir_numero("ingresa el monto del prestamo que quieres solicitar:")
interes_anual = pedir_numero("ingresa la tasa de interes anual (en porcentaje):")
plazo = pedir_numero("ingresa el plazo del prestamo en meses:", int)

while True:
    if prestamo <= 0:
        print("Error: el monto del prestamo debe ser mayor a 0.")
        prestamo = pedir_numero("ingresa el monto del prestamo que quieres solicitar:")
    elif interes_anual < 0:
        print("Error: la tasa de interes anual no puede ser negativa.")
        interes_anual = pedir_numero("ingresa la tasa de interes anual (en porcentaje):")
    elif plazo <= 0:
        print("Error: el plazo del prestamo debe ser mayor a 0.")
        plazo = pedir_numero("ingresa el plazo del prestamo en meses:", int)
    else:
        break

interes_mensual = interes_anual / 100 / 12

if interes_mensual == 0:
    cuota_mensual = prestamo / plazo
else:
    cuota_mensual = prestamo * (interes_mensual * (1 + interes_mensual) ** plazo) / ((1 + interes_mensual) ** plazo - 1)

saldo = prestamo

print(f"\n{'Mes':<6}{'Saldo':>12}{'Cuota':>12}{'Interes':>12}{'Capital':>12}")
print("-" * 54)

for mes in range(1, plazo + 1):
    interes = saldo * interes_mensual
    capital = cuota_mensual - interes
    saldo = saldo - capital
    print(f"{mes:<6} | {saldo:>12.2f} | {cuota_mensual:>12.2f} |{interes:>12.2f} |{capital:>12.2f}")
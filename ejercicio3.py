#3. Dada la siguiente fórmula: 
#salario_neto = salario_base + (horas_extras * pago_hora_extra) + bono - (salario_base * afp/100) - (salario_base * salud/100)
#Mostrar salario bruto (sin descuentos), descuentos totales y salario neto.

salario_base= int(input("Ingresa tu salario base: "))
horas_extra= int(input("Ingresa horas extra: "))
pago_hora_extra=int(input("Ingresa el pago por hora extra: "))
bono=int(input("Ingresa tu bono: "))
afp=int(input("Ingresa tu descuento por afp %: "))
salud=int(input("Ingresa tu descuento por salud en %: "))

salario_neto=salario_base + (horas_extra * pago_hora_extra) + bono - (salario_base * afp/100) - (salario_base * salud/100)

print("Salario bruto: ",salario_base,"Descuentos totales: ", ((salario_base * afp/100) + (salario_base * salud/100)), "Salario neto: ", salario_neto)



#4. Programa iterativo. Calculadora de impuestos progresivos 
#Ingresar el ingreso mensual. El ingreso anual es 12 ingresos mensuales mas 2 aguinaldos que son un sueldo completo. 
#Calcular el impuesto aplicando tramos progresivos, por ejemplo: 
#Rango 
#[0 – 20000] 
#Tasa 
#0% 
#<20000 – 50000] 10% 
#<50000 – 100000] 20% 
#Mayor a 100000 
#30% 
#El impuesto se calcula por tramo, no tomando la tasa completa sobre el total. 
#Ejemplo con sueldo mensual de 5000 (anual sería 70000) 
#[0 – 20000] → 0 
#<20000 – 50000] → 30,000 × 10% = 3000 
#<50000 - 70000 → 20,000 × 20% = 4000 
#Total impuesto = 7,000 
#El programa debe mostrar: 
#• Impuesto por tramo 
#• Total de impuestos 
#• Tasa efectiva real (impuesto / ingreso) × 100 en %

def calculadora_impuestos():
    print("Calculadora de Impuestos")
    while True:
        try:
            # Entrada
            ingreso_mensual = float(input("\nIngrese el sueldo mensual (0 para salir): "))
            
            if ingreso_mensual == 0:
                print("Saliendo del programa")
                break
                
            ingreso_anual = ingreso_mensual * 14
            print(f"Ingreso Anual calculado (14 sueldos): {ingreso_anual:,.2f}")
            print("-" * 50)
            print(f"{'Rango del Tramo':<30} | {'Tasa':<5} | {'Impuesto'}")
            print("-" * 50)
            
            # --- CORRECCIÓN: Puntos en lugar de comas ---
            tramos = [
                (20000, 0.0),       
                (50000, 0.10),      # <--- 0.10 (PUNTO)
                (100000, 0.20),     # <--- 0.20 (PUNTO)
                (float('inf'), 0.30)# <--- 0.30 (PUNTO)
            ]
            
            impuesto_total = 0
            limite_anterior = 0

            # Bucle de cálculo
            for limite_superior, tasa in tramos:
                if ingreso_anual <= limite_anterior:
                    break

                techo_calculo = min(ingreso_anual, limite_superior)
                monto_tramo = techo_calculo - limite_anterior
                
                impuesto_fragmento = monto_tramo * tasa
                impuesto_total += impuesto_fragmento

                rango_str = f"De {limite_anterior:,.0f} a {techo_calculo:,.0f}"

                # Imprimir fila
                print(f"{rango_str:<30} | {tasa*100:>3.0f}%  | {impuesto_fragmento:,.2f}")
                
                limite_anterior = limite_superior

            # Resultados finales
            if ingreso_anual > 0:
                tasa_efectiva = (impuesto_total / ingreso_anual) * 100
            else:
                tasa_efectiva = 0
            
            print("-" * 50)
            print(f"Total de Impuestos a pagar:   {impuesto_total:,.2f}")
            print(f"Tasa Efectiva Real:           {tasa_efectiva:.2f}%")
            print("-" * 50)

        except ValueError:
            print("Error: Revisa que los números sean válidos (usa punto para decimales).")

if __name__ == "__main__":
    calculadora_impuestos()
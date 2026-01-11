from suscripciones import *

datos = lee_suscripciones("./data/suscripciones.csv")
print(f"Total suscripciones: {len(datos)}")

print("Las tres primeras:")
for dato in datos[:3]:
    print(dato)
    
print("Las tres primeras:")
for dato in datos[-3:]:
    print(dato)
    
print("----------------------------------")
print("EJERCICIO 2:")
print(suscripciones_mas_rentables(datos, 3))

print("----------------------------------")
print("EJERCICIO 3")
plan, numero_perfiles = plan_mas_perfiles(datos)
print(plan_mas_perfiles(datos))
print(f"Sin filtrar, el plan con mas perfiles acumulados es: {plan} con {numero_perfiles}")

print("----------------------------------")
print(media_dias_por_plan(datos))

print("----------------------------------")
print(addon_mas_popular_por_año(datos))

print("----------------------------------")
print(evolucion_años(datos))
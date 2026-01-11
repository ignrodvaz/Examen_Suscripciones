from collections import defaultdict
import csv
from datetime import date, datetime
from typing import NamedTuple

 
Suscripcion = NamedTuple("Suscripcion", 
                         [("nombre", str), 
                          ("dni", str), 
                          ("fecha_inicio", date), 
                          ("fecha_fin", date | None), # Será None si la suscripción sigue activa 
                          ("tipo_plan", str), 
                          ("num_perfiles", int), 
                          ("precio_mensual", float), 
                          ("addons", list[str]) 
                         ])

def lee_suscripciones(ruta_fichero: str) -> list[Suscripcion]:
    with open(ruta_fichero, encoding="utf-8") as f:
        lector = csv.reader(f, delimiter=",")
        next(lector)
        lista_suscripciones = []
        for (nombre, dni, fecha_incio, fecha_fin, tipo_plan, num_perfiles, precio_mensual, addons) in lector:
            fecha_inicio = datetime.strptime(fecha_incio, "%Y-%m-%d").date()
            fecha_fin = parsea_fecha_fin(fecha_fin)
            num_perfiles = int(num_perfiles)
            precio_mensual = float(precio_mensual)
            addons = parsea_addons(addons)
            suscripciones = Suscripcion(nombre, dni, fecha_inicio, fecha_fin, tipo_plan, num_perfiles, precio_mensual, addons)
            lista_suscripciones.append(suscripciones)
    return lista_suscripciones
            
            
def parsea_addons(addons) -> list[str]:
    return addons.strip().split(",")
            
            
def parsea_fecha_fin(fecha_fin):
    if not fecha_fin:
        return None
    return datetime.strptime(fecha_fin, "%Y-%m-%d").date()

def suscripciones_mas_rentables(suscripciones: list[Suscripcion], n: int = 3, tipos_plan: set[str]|None = None) -> list[tuple[str, float]]:
    diccionario = {}
    
    for sub in suscripciones:
        fecha_final = sub.fecha_fin if sub.fecha_fin else date.today()
        
        dias_totales = (fecha_final - sub.fecha_inicio).days
        precio_diario = sub.precio_mensual / 30
        importe = precio_diario * dias_totales
        
        if sub.dni not in diccionario:
            diccionario[sub.dni] = 0.0
        diccionario[sub.dni] += importe
        
    ordenado = sorted(diccionario.items(), key= lambda x:x[1], reverse=True)
    return ordenado[:n]

def plan_mas_perfiles(suscripciones: list[Suscripcion], fecha_ini: date|None = None, fecha_fin: date|None = None) -> tuple[str, int]:
    dicc = defaultdict(int)
    for sub in suscripciones:
        if (fecha_ini is None or sub.fecha_inicio >= fecha_ini) and (fecha_fin is None or sub.fecha_inicio <= fecha_fin):
            dicc[sub.tipo_plan] += sub.num_perfiles
    return max(dicc.items(), key=lambda x:x[1])

def media_dias_por_plan(suscripciones: list[Suscripcion]) -> dict[str, float]:
    dicc_dias = defaultdict(float)
    contador = defaultdict(int)
    for sub in suscripciones:
        if sub.fecha_fin is not None:
            dicc_dias[sub.tipo_plan] += ((sub.fecha_fin - sub.fecha_inicio).days)
            contador[sub.tipo_plan] += 1
    res = {}
    for plan, dias in dicc_dias.items():
        cont = contador[plan]
        res[plan] = dias / cont
    return res

def addon_mas_popular_por_año(suscripciones: list[Suscripcion]) -> dict[int,str]:
    conteo_por_anyo = defaultdict(lambda: defaultdict(int))
    for sub in suscripciones:
        anyo = sub.fecha_inicio.year
        for addon in sub.addons:
            conteo_por_anyo[anyo][addon] += 1
    res = {}
    for anyo, contadores_addons in conteo_por_anyo.items():
        if contadores_addons:
            addon_ganador = max(contadores_addons, key=contadores_addons.get)
            res[anyo] = addon_ganador
    return res

def evolucion_años(suscripciones: list[Suscripcion]) -> list[tuple[int, int]]:
    conteo = defaultdict(int)
    for sub in suscripciones:
        usuario_alta = sub.fecha_inicio.year
        usuario_baja = sub.fecha_fin.year if sub.fecha_fin else 0
        if usuario_alta:
            conteo[sub.fecha_inicio.year] += 1
        if usuario_baja:
            conteo[sub.fecha_fin.year] -= 1
    lista_balances = sorted(conteo.items())
    res = []
    for i in range(1, len(lista_balances)):
        anyo_actual, valor_actual = lista_balances[i]
        anyo_anterior, valor_anterior = lista_balances[i-1]
        diferencia = valor_actual - valor_anterior
        res.append((anyo_actual, diferencia))
        
    return res
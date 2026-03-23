from datetime import datetime, timezone
from collections import defaultdict

def calcular_tiempo_promedio(solicitudes):

    fecha_actual = datetime.now(timezone.utc)
    inicio_mes = fecha_actual.replace(day=1, hour=0, minute=0, second=0, microsecond=0)

    solicitudes_completadas_mes = []
    tiempos_completado = []

    for issue in solicitudes:
        resolutiondate_str = issue['fields'].get('resolutiondate')
        created_str = issue['fields'].get('created')

        if resolutiondate_str and created_str:
            fecha_resolucion = datetime.fromisoformat(resolutiondate_str).astimezone(timezone.utc)
            fecha_creacion = datetime.fromisoformat(created_str).astimezone(timezone.utc)

            if fecha_resolucion >= inicio_mes:
                tiempo_transcurrido = fecha_resolucion - fecha_creacion
                dias = tiempo_transcurrido.total_seconds() / 86400

                solicitudes_completadas_mes.append({
                    'key': issue['key'],
                    'dias': dias,
                    'estado': issue['fields']['status']['name']
                })
                tiempos_completado.append(dias)

    if tiempos_completado:
        tiempo_promedio = sum(tiempos_completado) / len(tiempos_completado)
        tiempo_min = min(tiempos_completado)
        tiempo_max = max(tiempos_completado)
    else:
        tiempo_promedio = 0
        tiempo_min = 0
        tiempo_max = 0

    return {
        "tiempo_promedio": tiempo_promedio,
        "tiempo_min": tiempo_min,
        "tiempo_max": tiempo_max,
        "total": len(solicitudes_completadas_mes)
    }


def calcular_ratio_aceptacion(solicitudes):

    ESTADOS_APROBADOS = ["Compra Completada", "En Proceso de Adquisición", "Aprobada - Pendiente Compra"]
    ESTADOS_RECHAZADOS = ["Rechazada"]

    total = len(solicitudes)
    aprobadas = len([s for s in solicitudes if s['fields']['status']['name'] in ESTADOS_APROBADOS])
    rechazadas = len([s for s in solicitudes if s['fields']['status']['name'] in ESTADOS_RECHAZADOS])
    en_proceso = total - aprobadas - rechazadas
    procesadas = aprobadas + rechazadas

    if procesadas > 0:
        ratio_aceptacion = (aprobadas / procesadas) * 100
    else:
        ratio_aceptacion = 0

    return {
        "ratio": ratio_aceptacion,
        "aprobadas": aprobadas,
        "rechazadas": rechazadas,
        "en_proceso": en_proceso
    }


def calcular_gasto_por_categoria(solicitudes, FIELD_MONTO, FIELD_CATEGORIA):

    gastos_por_categoria = defaultdict(lambda: {'total': 0, 'count': 0})

    for issue in solicitudes:
        categoria_field = issue['fields'].get(FIELD_CATEGORIA)
        categoria = categoria_field.get('value') if categoria_field else 'Sin Categoría'
        monto = issue['fields'].get(FIELD_MONTO, 0) or 0

        gastos_por_categoria[categoria]['total'] += monto
        gastos_por_categoria[categoria]['count'] += 1

    resultado = []

    for categoria, datos in gastos_por_categoria.items():
        resultado.append({
            "categoria": categoria,
            "total": datos['total'],
            "count": datos['count']
        })

    return resultado
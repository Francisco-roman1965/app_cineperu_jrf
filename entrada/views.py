from django.shortcuts import render
from django.http import Http404

# ============================================
# DATOS HARDCODEADOS (Entradas)
# ============================================

ENTRADAS_HARDCODE = [
    # Entradas para función 1
    {'id': 1, 'funcion_id': 1, 'codigo': 'ENT-001', 'asiento': 'A1', 'estado': 'VENDIDA',
     'fecha_venta': '2024-03-14 10:30', 'precio': 18.50},
    {'id': 2, 'funcion_id': 1, 'codigo': 'ENT-002', 'asiento': 'A2', 'estado': 'VENDIDA',
     'fecha_venta': '2024-03-14 10:31', 'precio': 18.50},
    {'id': 3, 'funcion_id': 1, 'codigo': 'ENT-003', 'asiento': 'A3', 'estado': 'VENDIDA',
     'fecha_venta': '2024-03-14 14:20', 'precio': 18.50},
    {'id': 4, 'funcion_id': 1, 'codigo': 'ENT-004', 'asiento': 'B1', 'estado': 'RESERVADA',
     'fecha_venta': '2024-03-14 15:45', 'precio': 18.50},
    {'id': 5, 'funcion_id': 1, 'codigo': 'ENT-005', 'asiento': 'B2', 'estado': 'VENDIDA',
     'fecha_venta': '2024-03-14 16:10', 'precio': 18.50},

    # Entradas para función 2
    {'id': 6, 'funcion_id': 2, 'codigo': 'ENT-006', 'asiento': 'C1', 'estado': 'VENDIDA',
     'fecha_venta': '2024-03-14 11:20', 'precio': 22.00},
    {'id': 7, 'funcion_id': 2, 'codigo': 'ENT-007', 'asiento': 'C2', 'estado': 'VENDIDA',
     'fecha_venta': '2024-03-14 12:30', 'precio': 22.00},
    {'id': 8, 'funcion_id': 2, 'codigo': 'ENT-008', 'asiento': 'D1', 'estado': 'UTILIZADA',
     'fecha_venta': '2024-03-13 18:20', 'precio': 22.00},
    {'id': 9, 'funcion_id': 2, 'codigo': 'ENT-009', 'asiento': 'D2', 'estado': 'CANCELADA',
     'fecha_venta': '2024-03-14 09:15', 'precio': 22.00},

    # Entradas para función 3 (agotada)
    {'id': 10, 'funcion_id': 3, 'codigo': 'ENT-010', 'asiento': 'E1', 'estado': 'VENDIDA',
     'fecha_venta': '2024-03-12 20:10', 'precio': 25.00},
    {'id': 11, 'funcion_id': 3, 'codigo': 'ENT-011', 'asiento': 'E2', 'estado': 'VENDIDA',
     'fecha_venta': '2024-03-12 20:15', 'precio': 25.00},
    {'id': 12, 'funcion_id': 3, 'codigo': 'ENT-012', 'asiento': 'F1', 'estado': 'VENDIDA',
     'fecha_venta': '2024-03-13 08:30', 'precio': 25.00},

    # Entradas para función 6
    {'id': 13, 'funcion_id': 6, 'codigo': 'ENT-013', 'asiento': 'G1', 'estado': 'VENDIDA',
     'fecha_venta': '2024-03-14 13:40', 'precio': 15.00},
    {'id': 14, 'funcion_id': 6, 'codigo': 'ENT-014', 'asiento': 'G2', 'estado': 'VENDIDA',
     'fecha_venta': '2024-03-14 14:20', 'precio': 15.00},
    {'id': 15, 'funcion_id': 6, 'codigo': 'ENT-015', 'asiento': 'H1', 'estado': 'VENDIDA',
     'fecha_venta': '2024-03-14 15:00', 'precio': 15.00},
    {'id': 16, 'funcion_id': 6, 'codigo': 'ENT-016', 'asiento': 'H2', 'estado': 'RESERVADA',
     'fecha_venta': '2024-03-14 16:30', 'precio': 15.00},

    # Entradas para función 10
    {'id': 17, 'funcion_id': 10, 'codigo': 'ENT-017', 'asiento': 'I1', 'estado': 'VENDIDA',
     'fecha_venta': '2024-03-13 19:45', 'precio': 20.00},
    {'id': 18, 'funcion_id': 10, 'codigo': 'ENT-018', 'asiento': 'I2', 'estado': 'VENDIDA',
     'fecha_venta': '2024-03-13 20:00', 'precio': 20.00},
    {'id': 19, 'funcion_id': 10, 'codigo': 'ENT-019', 'asiento': 'J1', 'estado': 'VENDIDA',
     'fecha_venta': '2024-03-14 09:30', 'precio': 20.00},

    # Entradas para función 19 (VIP)
    {'id': 20, 'funcion_id': 19, 'codigo': 'ENT-020', 'asiento': 'VIP1', 'estado': 'VENDIDA',
     'fecha_venta': '2024-03-10 11:20', 'precio': 22.00},
    {'id': 21, 'funcion_id': 19, 'codigo': 'ENT-021', 'asiento': 'VIP2', 'estado': 'VENDIDA',
     'fecha_venta': '2024-03-10 11:25', 'precio': 22.00},
    {'id': 22, 'funcion_id': 19, 'codigo': 'ENT-022', 'asiento': 'VIP3', 'estado': 'RESERVADA',
     'fecha_venta': '2024-03-14 17:50', 'precio': 22.00},
]


# ============================================
# VISTAS
# ============================================

def entradas_list_view(request, id_funcion):
    """
    Vista para listar entradas de una función (URL: /funciones/<id_funcion>/entradas/)
    Template: cine/templates/cine/entradas_list.html
    """
    # Obtener información de la función
    from funcion.views import FUNCIONES_HARDCODE

    funcion_info = None
    for funcion in FUNCIONES_HARDCODE:
        if funcion['id'] == id_funcion:
            funcion_info = funcion
            break

    if not funcion_info:
        raise Http404("Función no encontrada")

    # Filtrar entradas por función
    entradas_filtradas = [e for e in ENTRADAS_HARDCODE if e['funcion_id'] == id_funcion]

    # Calcular estadísticas
    total_vendidas = sum(1 for e in entradas_filtradas if e['estado'] == 'VENDIDA')
    total_reservadas = sum(1 for e in entradas_filtradas if e['estado'] == 'RESERVADA')
    total_recaudado = sum(e['precio'] for e in entradas_filtradas if e['estado'] in ['VENDIDA', 'UTILIZADA'])

    context = {
        'funcion': funcion_info,
        'entradas': entradas_filtradas,
        'total_entradas': len(entradas_filtradas),
        'total_vendidas': total_vendidas,
        'total_reservadas': total_reservadas,
        'total_recaudado': total_recaudado
    }

    return render(request, 'cine/entradas_list.html', context)

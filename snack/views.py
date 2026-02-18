from django.shortcuts import render
from django.http import Http404

# ============================================
# DATOS HARDCODEADOS (Snacks)
# ============================================

SNACKS_HARDCODE = [
    # Snacks para entrada 1
    {'id': 1, 'entrada_id': 1, 'producto': 'Cancha Mediana', 'cantidad': 1, 'precio_unitario': 8.50},
    {'id': 2, 'entrada_id': 1, 'producto': 'Gaseosa 500ml', 'cantidad': 1, 'precio_unitario': 7.00},

    # Snacks para entrada 2
    {'id': 3, 'entrada_id': 2, 'producto': 'Combo Personal', 'cantidad': 1, 'precio_unitario': 15.00},
    {'id': 4, 'entrada_id': 2, 'producto': 'Hot Dog', 'cantidad': 1, 'precio_unitario': 9.00},

    # Snacks para entrada 5
    {'id': 5, 'entrada_id': 5, 'producto': 'Cancha Grande', 'cantidad': 2, 'precio_unitario': 12.00},
    {'id': 6, 'entrada_id': 5, 'producto': 'Gaseosa 1L', 'cantidad': 2, 'precio_unitario': 10.00},
    {'id': 7, 'entrada_id': 5, 'producto': 'Nachos con Queso', 'cantidad': 1, 'precio_unitario': 11.00},

    # Snacks para entrada 6
    {'id': 8, 'entrada_id': 6, 'producto': 'Cancha Mediana', 'cantidad': 1, 'precio_unitario': 8.50},

    # Snacks para entrada 10
    {'id': 9, 'entrada_id': 10, 'producto': 'Combo VIP', 'cantidad': 1, 'precio_unitario': 25.00},
    {'id': 10, 'entrada_id': 10, 'producto': 'Vino', 'cantidad': 1, 'precio_unitario': 15.00},

    # Snacks para entrada 13
    {'id': 11, 'entrada_id': 13, 'producto': 'Cancha Pequeña', 'cantidad': 2, 'precio_unitario': 6.00},
    {'id': 12, 'entrada_id': 13, 'producto': 'Gaseosa 500ml', 'cantidad': 2, 'precio_unitario': 7.00},

    # Snacks para entrada 17
    {'id': 13, 'entrada_id': 17, 'producto': 'Combo Familiar', 'cantidad': 1, 'precio_unitario': 35.00},
    {'id': 14, 'entrada_id': 17, 'producto': 'Gaseosa 2L', 'cantidad': 1, 'precio_unitario': 12.00},

    # Snacks para entrada 20 (VIP)
    {'id': 15, 'entrada_id': 20, 'producto': 'Champagne', 'cantidad': 1, 'precio_unitario': 30.00},
    {'id': 16, 'entrada_id': 20, 'producto': 'Cancha Premium', 'cantidad': 1, 'precio_unitario': 15.00},
    {'id': 17, 'entrada_id': 20, 'producto': 'Chocolate', 'cantidad': 2, 'precio_unitario': 8.00},

    # Más snacks para otras entradas
    {'id': 18, 'entrada_id': 3, 'producto': 'Gaseosa 500ml', 'cantidad': 1, 'precio_unitario': 7.00},
    {'id': 19, 'entrada_id': 8, 'producto': 'Cancha Mediana', 'cantidad': 1, 'precio_unitario': 8.50},
    {'id': 20, 'entrada_id': 12, 'producto': 'Combo Personal', 'cantidad': 2, 'precio_unitario': 15.00},
    {'id': 21, 'entrada_id': 15, 'producto': 'Hot Dog', 'cantidad': 1, 'precio_unitario': 9.00},
    {'id': 22, 'entrada_id': 18, 'producto': 'Nachos con Queso', 'cantidad': 1, 'precio_unitario': 11.00},
]


# ============================================
# VISTAS
# ============================================

def snacks_list_view(request, id_entrada):
    """
    Vista para listar snacks de una entrada (URL: /entradas/<id_entrada>/snacks/)
    Template: cine/templates/cine/snacks_list.html
    """
    # Verificar que la entrada existe
    from entrada.views import ENTRADAS_HARDCODE

    entrada_existe = False
    for entrada in ENTRADAS_HARDCODE:
        if entrada['id'] == id_entrada:
            entrada_existe = True
            break

    if not entrada_existe:
        raise Http404("Entrada no encontrada")

    # Filtrar snacks por entrada
    snacks_filtrados = [s for s in SNACKS_HARDCODE if s['entrada_id'] == id_entrada]

    # Calcular total de snacks
    total_snacks = 0
    for snack in snacks_filtrados:
        total_snacks += snack['cantidad'] * snack['precio_unitario']

    # Agrupar snacks por categoría (simulada)
    snacks_con_subtotal = []
    for snack in snacks_filtrados:
        snack_con_subtotal = snack.copy()
        snack_con_subtotal['subtotal'] = snack['cantidad'] * snack['precio_unitario']
        snacks_con_subtotal.append(snack_con_subtotal)

    context = {
        'entrada_id': id_entrada,
        'snacks': snacks_con_subtotal,
        'total_snacks': total_snacks,
        'cantidad_productos': len(snacks_filtrados),
        'total_items': sum(s['cantidad'] for s in snacks_filtrados)
    }

    return render(request, 'cine/snacks_list.html', context)
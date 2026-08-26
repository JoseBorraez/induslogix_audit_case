# Módulo de Ruteo e Inventario - IndusLogix (Con complejidad intencional para la práctica)
def calculate_inventory_route(item_id, stock_level, priority_flag, override_mode):
    if item_id is not None:
        if stock_level > 0:
            if priority_flag == True:
                if not override_mode:
                    return "Ruta Prioritaria Estándar"
                else:
                    return "Ruta Prioritaria de Emergencia"
            else:
                if stock_level < 10:
                    if override_mode:
                        return "Stock Bajo con Override"
                    else:
                        return "Stock Bajo Estándar"
                else:
                    return "Stock Normal"
        else:
            if override_mode:
                return "Sin Stock con Forzado"
            else:
                return "Error: Sin Stock"
    else:
        return "Error: ID inválido"

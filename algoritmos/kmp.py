def compute_failure_function(P):
    """
    Computa la función de fallo para el algoritmo KMP.
    Optimizado para patrones de ciberacoso (case insensitive y manejo de caracteres especiales).
    
    Args:
        P (str): Patrón a buscar
        
    Returns:
        list: Lista con los valores de la función de fallo
    """
    m = len(P)
    valor_f = [0] * m
    k = 0  # Longitud del prefijo coincidente actual
    
    for j in range(1, m):
        # Hacemos la comparación case insensitive para mejor detección
        while k > 0 and P[j].lower() != P[k].lower():
            k = valor_f[k - 1]
        if P[j].lower() == P[k].lower():
            k += 1
            valor_f[j] = k
            
    return valor_f

def find_kmp(T, P, case_sensitive=False):
    """
    Implementación mejorada del algoritmo KMP para detección de patrones de ciberacoso.
    
    Args:
        T (str): Texto donde buscar
        P (str): Patrón a buscar
        case_sensitive (bool): Si la búsqueda debe distinguir mayúsculas/minúsculas
        
    Returns:
        list: Lista de tuplas con (posición_inicio, posición_fin) de todas las coincidencias
    """
    n, m = len(T), len(P)
    matches = []
    
    if m == 0 or n == 0 or m > n:
        return matches
    
    # Preprocesamiento del patrón
    failure = compute_failure_function(P)
    
    j = 0  # Índice en el texto
    k = 0  # Índice en el patrón
    
    while j < n:
        # Comparación con opción case insensitive
        if (case_sensitive and T[j] == P[k]) or (not case_sensitive and T[j].lower() == P[k].lower()):
            if k == m - 1:
                # Coincidencia completa encontrada
                matches.append((j - m + 1, j))
                k = failure[k]  # Continuar buscando más coincidencias
            else:
                k += 1
            j += 1
        elif k > 0:
            k = failure[k - 1]
        else:
            j += 1
            
    return matches
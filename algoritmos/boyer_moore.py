def build_last_occurrence(P, case_sensitive=False):
    """
    Construye la tabla de últimas ocurrencias para Boyer-Moore.
    Optimizada para detección de ciberacoso.
    
    Args:
        P (str): Patrón a buscar
        case_sensitive (bool): Si la búsqueda distingue mayúsculas/minúsculas
        
    Returns:
        dict: Tabla de últimas ocurrencias
    """
    last = {}
    for i in range(len(P)):
        char = P[i] if case_sensitive else P[i].lower()
        last[char] = i  # Guardamos la última posición de cada carácter
    return last

def find_boyer_moore(T, P, case_sensitive=False):
    """
    Implementación mejorada del algoritmo Boyer-Moore para detección de ciberacoso.
    
    Args:
        T (str): Texto donde buscar
        P (str): Patrón a buscar
        case_sensitive (bool): Si la búsqueda distingue mayúsculas/minúsculas
        
    Returns:
        list: Lista de tuplas con (posición_inicio, posición_fin) de todas las coincidencias
    """
    n, m = len(T), len(P)
    matches = []
    
    if m == 0 or n == 0 or m > n:
        return matches
    
    # Preprocesamiento
    last = build_last_occurrence(P, case_sensitive)
    
    i = m - 1  # Índice en el texto
    k = m - 1  # Índice en el patrón
    
    while i < n:
        # Comparación con opción case insensitive
        current_text_char = T[i] if case_sensitive else T[i].lower()
        current_pattern_char = P[k] if case_sensitive else P[k].lower()
        
        if current_text_char == current_pattern_char:
            if k == 0:
                # Coincidencia completa encontrada
                matches.append((i, i + m - 1))
                # Reiniciamos la búsqueda después de esta coincidencia
                i += m + 1
                k = m - 1
            else:
                i -= 1
                k -= 1
        else:
            # Regla del mal carácter
            j = last.get(current_text_char, -1)
            i = i + m - min(k, j + 1)
            k = m - 1
            
    return matches
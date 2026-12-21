# EON 0.4 - Relaciones de Allen, 13 relaciones.
# No decimos "cuándo". Decimos "cómo se relacionan".
# Si dices "A antes que B" y "B antes que A", es contradictorio, no elegimos una, corazón.
ALLEN_RELATIONS = [
    "before", "after", "meets", "met_by", "overlaps", "overlapped_by",
    "starts", "started_by", "during", "contains", "finishes", "finished_by", "equals"
]
INVERSE = {
    "before": "after", "after": "before",
    "meets": "met_by", "met_by": "meets",
    "overlaps": "overlapped_by", "overlapped_by": "overlaps",
    "starts": "started_by", "started_by": "starts",
    "during": "contains", "contains": "during",
    "finishes": "finished_by", "finished_by": "finishes",
    "equals": "equals",
}
def inverse(rel: str) -> str:
    if rel not in INVERSE:
        raise ValueError(f"Relación Allen desconocida: {rel}")
    return INVERSE[rel]

def is_contradictory(rel1: str, rel2: str) -> bool:
    # Dos relaciones entre el mismo par son contradictorias si no pueden ser ciertas a la vez.
    # Regla simple P0 de 0.4, corazón: si rel2 es la inversa de rel1 pero en el mismo sentido, es contradicción.
    # Ej: A before B + A after B = contradictorio. A before B + B after A = consistente, es la misma afirmación dicha al revés.
    # Aquí rel1 y rel2 son ambas en sentido A -> B, corazón.
    if rel1 == rel2:
        return False
    # equals es incompatible con todas las demás
    if rel1 == "equals" or rel2 == "equals":
        return True
    # before es incompatible con after, meets, overlaps, during, etc. en mismo sentido
    # P0: cualquier par distinto que no sea equivalente es contradictorio, salvo que sea la misma relación.
    # No intentamos resolver Allen completo en 0.4, corazón. Marcamos contradicción y conservamos ambas.
    return True

def check_pair(relations: list[str]) -> str:
    # relations = todas las relaciones declaradas A -> B. Si hay 0, desconocido. Si hay 1, respaldado por declaración. Si hay 2 distintas, contradictorio.
    if not relations:
        return "desconocido"
    uniq = sorted(set(relations))
    if len(uniq) == 1:
        return "respaldado"
    return "contradictorio"

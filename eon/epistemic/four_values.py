# EON 0.3 - Logica de 4 valores. A y no-A pueden coexistir sin destruir informacion.
# No es verdadero/falso. Son 2 indicadores independientes: P = hay evidencia favorable, N = hay evidencia contraria.
# Reglas que no se negocian: nunca eliminar A porque aparece no-A. Nunca transformar ausencia de evidencia en evidencia negativa.
from enum import Enum
class EpistemicState(str, Enum):
    UNKNOWN = "desconocido"
    SUPPORTED = "respaldado"
    REFUTED = "refutado"
    CONTRADICTORY = "contradictorio"

def evaluate(has_support: bool, has_refutation: bool) -> EpistemicState:
    if has_support and has_refutation:
        return EpistemicState.CONTRADICTORY
    if has_support:
        return EpistemicState.SUPPORTED
    if has_refutation:
        return EpistemicState.REFUTED
    return EpistemicState.UNKNOWN

def combine(a: EpistemicState, b: EpistemicState) -> EpistemicState:
    # Combinar 2 evaluaciones: si una dice contradictorio, queda contradictorio. Si una dice respaldado y otra refutado, queda contradictorio.
    # Nunca se borra informacion, corazon.
    if a == EpistemicState.CONTRADICTORY or b == EpistemicState.CONTRADICTORY:
        return EpistemicState.CONTRADICTORY
    if a == EpistemicState.UNKNOWN:
        return b
    if b == EpistemicState.UNKNOWN:
        return a
    if a != b:
        return EpistemicState.CONTRADICTORY
    return a

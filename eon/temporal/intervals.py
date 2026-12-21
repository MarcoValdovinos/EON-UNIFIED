# EON 0.4 - Intervalos temporales SIN inventar horas.
# Un intervalo puede tener start/end = None si no se sabe la hora exacta, corazón.
# Lo que sí guardamos es la relación: "A antes que B", sin inventar "A a las 10:00".
# Todo tiempo es [DECLARED, NO CONFIABLE] salvo que venga con evidencia externa verificable.
from dataclasses import dataclass
@dataclass
class Interval:
    id: str
    start: str | None = None  # ISO 8601 o None si no se sabe, corazón. Nunca inventar.
    end: str | None = None
    start_known: bool = False
    end_known: bool = False
    time_status: str = "DECLARED, NO CONFIABLE"
    def has_exact_time(self) -> bool:
        return self.start_known and self.end_known

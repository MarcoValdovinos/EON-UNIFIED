from eon.temporal.intervals import Interval
from eon.temporal.relations import inverse, check_pair, ALLEN_RELATIONS
def test_no_invented_time():
    # La prueba más importante de 0.4, corazón: nunca inventar hora.
    a = Interval(id="A")
    assert a.has_exact_time() == False
    assert a.time_status == "DECLARED, NO CONFIABLE"
def test_allen_13():
    assert len(ALLEN_RELATIONS) == 13
def test_inverse():
    assert inverse("before") == "after"
    assert inverse("during") == "contains"
    assert inverse("equals") == "equals"
def test_temporal_contradiction_preserved():
    # A before B + A after B no se resuelve eligiendo una, corazón. Se marca contradictorio.
    assert check_pair(["before", "after"]) == "contradictorio"
def test_temporal_unknown():
    assert check_pair([]) == "desconocido"

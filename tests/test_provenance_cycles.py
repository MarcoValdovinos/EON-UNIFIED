from eon.provenance.cycles import find_cycles
def test_cycle_detected_not_deleted():
    edges=[{"from":"A","depends_on":"B"},{"from":"B","depends_on":"C"},{"from":"C","depends_on":"A"}]
    cycles=find_cycles(edges)
    assert len(cycles)>=1, "EON 0.3 FAIL: ciclo no detectado"
    # No declaramos falso, solo marcamos ciclo, corazón.
def test_no_cycle():
    edges=[{"from":"A","depends_on":"B"},{"from":"B","depends_on":"C"}]
    assert find_cycles(edges)==[]

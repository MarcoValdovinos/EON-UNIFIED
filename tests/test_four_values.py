from eon.epistemic.four_values import evaluate, combine, EpistemicState
def test_unknown():
    assert evaluate(False, False) == EpistemicState.UNKNOWN
def test_supported():
    assert evaluate(True, False) == EpistemicState.SUPPORTED
def test_refuted():
    assert evaluate(False, True) == EpistemicState.REFUTED
def test_contradictory_is_preserved():
    # La prueba más importante de EON 0.3, corazón: A y no-A coexisten.
    assert evaluate(True, True) == EpistemicState.CONTRADICTORY
def test_combine_supported_plus_refuted_is_contradictory():
    assert combine(EpistemicState.SUPPORTED, EpistemicState.REFUTED) == EpistemicState.CONTRADICTORY
def test_combine_unknown_does_not_erase():
    assert combine(EpistemicState.UNKNOWN, EpistemicState.SUPPORTED) == EpistemicState.SUPPORTED

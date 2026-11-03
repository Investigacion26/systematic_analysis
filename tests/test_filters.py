from hydrolit import filters

def test_no_false_positive_spanish_la():
    assert not filters.contains_dopant("la reacción ni siquiera ocurre")

def test_dopant_symbol():
    assert filters.contains_dopant("Ni-doped hydrotalcite")

def test_celsius():
    assert filters.contains_experiment("calcined at 500 °C")
import pytest
from experiments.srf011 import ObserverView, RelationalStructure

def sample():
    return RelationalStructure.create(("a","b","c"), {"r":[("a","b"),("b","c")],"s":[("b","a"),("c","b")]})

def test_rejects_malformed_structures():
    with pytest.raises(ValueError): RelationalStructure(("a","a"))
    with pytest.raises(ValueError): RelationalStructure(("a",), (("r",frozenset()),("r",frozenset())))
    with pytest.raises(ValueError): RelationalStructure.create(("a",), {"r":[("a","outside")]})

def test_relational_composition():
    assert sample().compose("r",sample(),"r") == frozenset({("a","c")})

def test_composition_associativity():
    x=RelationalStructure.create((0,1,2,3),{"a":[(0,1),(1,2)],"b":[(1,2),(2,3)],"c":[(2,3)]})
    ab=x.compose("a",x,"b"); bc=x.compose("b",x,"c")
    left={(i,k) for i,j in ab for m,k in x.relation("c") if j==m}
    right={(i,k) for i,j in x.relation("a") for m,k in bc if j==m}
    assert left == right == {(0,3)}

def test_induced_restriction():
    y=sample().restrict({"a","b"})
    assert y.relation("r")==frozenset({("a","b")})
    assert y.relation("s")==frozenset({("b","a")})

def test_restriction_rejects_unknown_element():
    with pytest.raises(ValueError): sample().restrict({"unknown"})

def test_relabelling_isomorphism():
    x=sample(); mapping={"a":10,"b":20,"c":30}; y=x.relabel(mapping)
    assert x.is_isomorphic_under(y,mapping)
    assert y.relation("r")==frozenset({(10,20),(20,30)})

def test_relabelling_requires_bijection():
    with pytest.raises(ValueError): sample().relabel({"a":1})
    with pytest.raises(ValueError): sample().relabel({"a":1,"b":1,"c":2})

def test_coarse_degree_profiles():
    assert sample().distinguishability_profiles("r")=={"a":(1,0),"b":(1,1),"c":(0,1)}

def test_observer_readout_partitions_subsystem():
    v=ObserverView.create(sample().restrict({"a","b"}),{"a":"x","b":"x"})
    assert v.outcomes()==frozenset({"x"})
    assert v.equivalence_classes()=={"x":frozenset({"a","b"})}

def test_observer_readout_must_cover_subsystem():
    with pytest.raises(ValueError): ObserverView.create(sample(),{"a":"x"})

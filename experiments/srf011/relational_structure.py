"""Finite typed binary relational structures; no physical semantics implied."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Hashable, Iterable, Mapping

Element = Hashable
Pair = tuple[Element, Element]

@dataclass(frozen=True)
class RelationalStructure:
    elements: tuple[Element, ...]
    relations: tuple[tuple[str, frozenset[Pair]], ...] = ()

    def __post_init__(self):
        if len(set(self.elements)) != len(self.elements):
            raise ValueError("elements must be unique")
        names = [name for name, _ in self.relations]
        if any(not isinstance(n, str) or not n.strip() for n in names) or len(set(names)) != len(names):
            raise ValueError("relation names must be non-empty and unique")
        carrier = set(self.elements)
        for name, pairs in self.relations:
            if any(len(p) != 2 or p[0] not in carrier or p[1] not in carrier for p in pairs):
                raise ValueError(f"relation {name!r} contains a pair outside the carrier")

    @classmethod
    def create(cls, elements: Iterable[Element], relations: Mapping[str, Iterable[Pair]] | None = None):
        return cls(tuple(elements), tuple(sorted((n, frozenset(p)) for n, p in (relations or {}).items())))

    def relation(self, name: str) -> frozenset[Pair]:
        try: return dict(self.relations)[name]
        except KeyError as exc: raise KeyError(f"unknown relation: {name}") from exc

    def restrict(self, subset: Iterable[Element]) -> "RelationalStructure":
        chosen = frozenset(subset)
        if not chosen.issubset(self.elements): raise ValueError("restriction contains elements outside the carrier")
        carrier = tuple(x for x in self.elements if x in chosen)
        return RelationalStructure.create(carrier, {n: ((a,b) for a,b in p if a in chosen and b in chosen) for n,p in self.relations})

    def relabel(self, mapping: Mapping[Element, Element]) -> "RelationalStructure":
        if set(mapping) != set(self.elements): raise ValueError("relabel mapping must cover the carrier exactly")
        if len(set(mapping.values())) != len(self.elements): raise ValueError("relabel mapping must be bijective")
        return RelationalStructure.create((mapping[x] for x in self.elements), {n: ((mapping[a],mapping[b]) for a,b in p) for n,p in self.relations})

    def is_isomorphic_under(self, other: "RelationalStructure", mapping: Mapping[Element, Element]) -> bool:
        try: return self.relabel(mapping).canonical_signature() == other.canonical_signature()
        except (ValueError, KeyError): return False

    def canonical_signature(self) -> tuple:
        return (frozenset(self.elements), tuple(sorted((n, frozenset(p)) for n,p in self.relations)))

    def compose(self, relation_name: str, other: "RelationalStructure", other_relation_name: str) -> frozenset[Pair]:
        if set(self.elements) != set(other.elements): raise ValueError("composition requires the same carrier")
        left, right = self.relation(relation_name), other.relation(other_relation_name)
        successors: dict[Element, set[Element]] = {}
        for middle, target in right: successors.setdefault(middle, set()).add(target)
        return frozenset((source,target) for source,middle in left for target in successors.get(middle, ()))

    def distinguishability_profiles(self, relation_name: str):
        pairs = self.relation(relation_name)
        return {x: (sum(a == x for a,_ in pairs), sum(b == x for _,b in pairs)) for x in self.elements}

@dataclass(frozen=True)
class ObserverView:
    subsystem: RelationalStructure
    readout: tuple[tuple[Element, Hashable], ...]

    def __post_init__(self):
        mapping = dict(self.readout)
        if len(mapping) != len(self.readout) or set(mapping) != set(self.subsystem.elements):
            raise ValueError("readout must assign exactly one outcome per subsystem element")

    @classmethod
    def create(cls, subsystem: RelationalStructure, readout: Mapping[Element, Hashable]):
        return cls(subsystem, tuple(readout.items()))

    def outcomes(self): return frozenset(value for _,value in self.readout)

    def equivalence_classes(self):
        groups: dict[Hashable, set[Element]] = {}
        for element, outcome in self.readout: groups.setdefault(outcome,set()).add(element)
        return {key:frozenset(value) for key,value in groups.items()}

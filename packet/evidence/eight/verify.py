"""Check saved rows against the mathematics, then replay their integer proofs."""
import argparse
from collections import Counter, defaultdict
from functools import cache
import gzip
from itertools import permutations
import json
from pathlib import Path

VARIABLES = list("mlLwsubtvedx")
LABELS = "subtvedx"
CHAINS = "subtve"
LAYERS = ("dbe", "xuv")
CERT = (Path(__file__).resolve().parents[1] / "sl-20261125-r2cert"
        / "produce" / "certificate.jsonl.gz")


class Reject(ValueError):
    pass


def need(condition, message):
    if not condition:
        raise Reject(message)


# Coefficient vectors include the constant in their last entry.
def linear(**coefficients):
    return tuple(coefficients.get(v, 0) for v in VARIABLES + ["unit"])


def add(*rows):
    return tuple(map(sum, zip(*rows)))


def opposite(row):
    return tuple(-entry for entry in row)


def diff(a, b):
    return tuple(x-y for x, y in zip(a, b))


@cache
def delta(p, z, wraps):
    return add(linear(m=int(wraps)), diff(linear(**{p: 1}), linear(**{z: 1})))


@cache
def scalar(case):
    small = case.endswith("narrow")
    lower = linear(l=1, unit=-3)
    capacity = linear(w=1, l=-1)
    length = linear(L=1, l=-1)
    if case == "D0":
        return {capacity, linear(l=1, w=-1, unit=-1)}
    if case.startswith("D1-"):
        return {lower, capacity, length,
                linear(l=-3, w=-1, unit=11) if small else linear(l=-3, L=-1, unit=11)}
    q = linear(L=1, w=-1) if small else linear()
    return {lower, capacity, length, linear(m=1, l=-1, L=-1, unit=-4),
            linear(m=1, w=-1, unit=-1), linear(m=1, l=-2, L=-2),
            linear(m=1, L=-2, w=-1, l=-2, unit=4),
            linear(L=1, w=-1, unit=-1) if small else linear(w=1, L=-1),
            add(linear(m=1, l=-5, L=-3, w=-1, unit=16), q)}


def structural(case, order):
    rows = scalar(case).copy()
    if not order:
        return rows
    rows.update([linear(**{order[0]: 1}, unit=-1),
                 linear(**{order[-1]: -1}, m=1, unit=-1)])
    for left, right in zip(order, order[1:]):
        rows.add(linear(**{left: -1, right: 1}, unit=-1))
    for z, depth in zip(CHAINS, [linear(unit=1), linear(l=1, unit=-1), linear(l=1),
                                 linear(unit=1), linear(L=1, unit=-1), linear(L=1)]):
        rows.add(add(linear(**{z: -1}, w=1), depth))
    layer = [p for p in order if p in LAYERS[0]]
    q = linear(L=1, w=-1) if case == "narrow" else linear()
    for i, p in enumerate(layer):
        f = layer[i-1]
        rows.add(add(delta(f, p, i!=0), linear(l=-3, L=-2, w=1, unit=6), q))
    return rows


# Index the recognizable budget inequality in each possible contact clause.
# The other alternatives will be reconstructed from the actual order.
@cache
def budgets():
    table = defaultdict(list)
    for j, layer in enumerate(LAYERS, 1):
        for p in layer:
            for z in CHAINS:
                if p == z:
                    continue
                for wrap in (False, True):
                    k = delta(p, z, wrap)
                    candidates = [("early", linear(l=-2, w=-1, unit=j+3)),
                                  ("pair", linear(m=-1, L=1, w=-(j==1),
                                                  l=-(j==2), unit=j-1))]
                    if z in "st":
                        candidates.append(("root", linear(w=-1, l=-2, L=-1, unit=j+4)))
                    for kind, bound in candidates:
                        table[add(k, bound)].append((kind, layer, p, z, wrap))
    return table


class Contacts:
    def __init__(self, order):
        self.pos = {p: i for i, p in enumerate(order)}

    def arc(self, p, z):
        # Bit i represents the positive gap from order[i] to its successor.
        start, stop = self.pos[z], self.pos[p]
        prefix = (1 << stop)-1
        before = (1 << start)-1
        return prefix ^ before ^ (255 if stop < start else 0)

    def distance(self, p, z):
        return delta(p, z, self.pos[p] < self.pos[z])

    @staticmethod
    def comparable(a, b):
        # Strict containment makes equality of the two distances impossible.
        return a != b and (a & b in (a, b))

    def matches(self, alternatives):
        actual = frozenset(frozenset(alt) for alt in alternatives)
        for alt in alternatives:
            if len(alt) != 1:
                continue
            budget, = alt
            for kind, layer, p, z, wrap in budgets().get(budget, ()):
                if wrap != (self.pos[p] < self.pos[z]):
                    continue
                k = self.distance(p, z)
                arc = self.arc(p, z)
                required = {frozenset([budget])}
                for a in layer:
                    for h in ("x" if kind == "root" else "xd"):
                        if a == p or a == h or self.comparable(arc, self.arc(a, h)):
                            continue
                        eq = diff(k, self.distance(a, h))
                        required.add(frozenset((eq, opposite(eq))))
                if kind != "pair":
                    if actual == required:
                        return True
                    continue
                for a in layer:
                    for y in CHAINS:
                        if a == p or y == z or a == y or self.comparable(arc, self.arc(a, y)):
                            continue
                        difference = diff(k, self.distance(a, y))
                        unequal = {frozenset([add(difference, linear(unit=-1))]),
                                   frozenset([add(opposite(difference), linear(unit=-1))])}
                        if required | unequal == actual:
                            return True
        return False


def row(raw):
    need(type(raw) is list and len(raw)==13 and all(type(n) is int for n in raw),
         "coefficient vector")
    return tuple(raw)


def index(i, seq):
    need(type(i) is int and 0 <= i < len(seq), "row or clause index")
    return seq[i]


def replay(node, path, clauses, counts):
    need(type(node) is list and node, "node")
    kind = node[0]
    if kind == "no":
        need(len(node)==2 and type(node[1]) is list and node[1], "leaf")
        result = [0]*13
        for term in node[1]:
            need(type(term) is list and len(term)==2, "weighted row")
            i, weight = term
            need(type(weight) is int and weight>0, "leaf multiplier")
            for col, value in enumerate(index(i, path)):
                result[col] += weight*value
        need(result[:-1]==[0]*12 and result[-1]<0, "leaf sum")
    elif kind == "clause":
        need(len(node)==3, "clause node")
        choices = index(node[1], clauses)
        children = node[2]
        need(type(children) is list and len(children)==len(choices), "clause coverage")
        for choice, child in zip(choices, children):
            replay(child, path+choice, clauses, counts)
    elif kind == "split":
        need(len(node)==4, "integer split")
        half = row(node[1])
        replay(node[2], path+[half], clauses, counts)
        replay(node[3], path+[add(opposite(half), linear(unit=-1))], clauses, counts)
    else:
        raise Reject("unknown node")
    counts[kind] += 1


def record(raw, remaining, counts):
    need(type(raw) is list and len(raw)==6, "record")
    case, order, names, base, saved, proof = raw
    need(type(case) is str and type(order) is str and (case, order) in remaining,
         "unexpected or repeated root")
    need(names==VARIABLES, "variable order")
    need(type(base) is list and type(saved) is list, "system")
    path = list(map(row, base))
    allowed = structural(case, order)
    contacts = Contacts(order)
    for r in path:
        need(r in allowed or (order and contacts.matches([[r]])), "base provenance")
    clauses = []
    for cl in saved:
        need(type(cl) is list and cl and all(type(a) is list and a for a in cl), "clause")
        choices = [list(map(row, alt)) for alt in cl]
        need(order and contacts.matches(choices), "clause provenance")
        clauses.append(choices)
    replay(proof, path, clauses, counts)
    remaining.remove((case, order))
    counts[case] += 1


def verify(path):
    remaining = {(c, "".join(o)) for c in ("narrow", "wide") for o in permutations(LABELS)}
    remaining.update((c, "") for c in ("D0", "D1-narrow", "D1-wide"))
    counts = Counter()
    with gzip.open(path, "rt", encoding="utf-8") as stream:
        for n, line in enumerate(stream, 1):
            try:
                record(json.loads(line), remaining, counts)
            except (Reject, ValueError) as error:
                raise Reject(f"record {n}: {error}") from error
    need(not remaining, f"missing {len(remaining)} roots")
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", type=Path, default=CERT)
    args = parser.parse_args()
    try:
        print(dict(verify(args.path)))
    except (ValueError, EOFError, OSError) as error:
        parser.exit(1, f"rejected: {error}\n")

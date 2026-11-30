"""Independent decoder of the order-labelled arithmetic trees (standard library)."""
import argparse
import gzip
import itertools
import json
from collections import Counter
from pathlib import Path

LABELS = "xdsbtve"  # b=s2, v=t_(L-1), e=t_L
LAYERS = ("dbe", "xsv")
# Kronecker encoding of small affine integer forms. Constant is the low digit.
# Every tested sum of weights is <10^6 and every row coefficient is <32.
# Thus a nonzero variable coefficient cannot carry away, or mimic, a constant.
RADIX = 1 << 40
L, M, W, *points = [RADIX**i for i in range(1, 11)]
X = dict(zip(LABELS, points))


class Geometry:
    def __init__(self, order):
        self.order = order
        points = list(map(X.get, order))
        self.base = [L-8, M-2*L-4, 3*L-1-M, W-2, M-2*L-W,
                     points[0]-1, M-1-points[-1]]
        self.base.extend(b-a-1 for a, b in zip(points, points[1:]))
        self.base.extend(W+h-X[p] for p, h in zip("sbtve", (1, 2, 1, L-1, L)))
        sorted_p = sorted(LAYERS[0], key=order.index)
        self.width = [self.distance(p, sorted_p[i-1])[0]-L
                      for i, p in enumerate(sorted_p)]
        self.clauses = set()
        self.singles()
        self.pairs()
        self.counts()
        self.by_arity = {}
        for clause in sorted(self.clauses):
            self.by_arity.setdefault(len(clause), []).append(clause)
        self.pending = {}
        self.possible = {(r + RADIX//2)//RADIX for clause in self.clauses
                         for option in clause for r in option}

    def distance(self, start, end):
        # Distance from start to end; mask contains the gaps traversed.
        a, b = map(self.order.index, (start, end))
        mask = sum(1 << (i % 7) for i in range(a, b + (7 if b<a else 0)))
        return X[end]-X[start]+(M if b<a else 0), mask

    def blocker_options(self, k, layer, targets):
        options = set()
        for p in layer:
            for z in targets:
                v, mask = self.distance(z,p)
                if mask == k[1]:
                    return None  # this contact is always blocked
                if mask & k[1] in (mask, k[1]):
                    continue  # strict inclusion of positive gaps
                delta = k[0]-v
                options.add((min(delta,-delta),max(delta,-delta)))
        return options

    def add(self, options):
        self.clauses.add(tuple(sorted(set(options))))

    def singles(self):
        for j, layer in enumerate(LAYERS,1):
            for p in layer:
                for z in "sbtve":
                    k = self.distance(z,p)
                    for targets, deadline in [("xd",W),("x",W+L-1)]:
                        if targets=="x" and z not in "st":
                            continue
                        blockers=self.blocker_options(k,layer,targets)
                        if blockers is not None:
                            self.add(blockers | {(k[0]+j-deadline-1,)})

    def pairs(self):
        for j, layer in enumerate(LAYERS,1):
            budget=M+(W if j==1 else 2)-L
            for p,q in itertools.combinations(layer,2):
                remaining=next(r for r in layer if r not in (p,q))
                for a,b in itertools.permutations("sbtve",2):
                    u,v=self.distance(a,p),self.distance(b,q)
                    if u[1]!=v[1] and (u[1]&v[1]) in (u[1],v[1]):
                        continue
                    different = {(u[0]-v[0]-1,), (v[0]-u[0]-1,)} if u!=v else set()
                    for k in (u,v):
                        for sources in (remaining,layer):
                            blockers=self.blocker_options(k,sources,"xd")
                            if blockers is not None:
                                self.add(different | blockers | {(k[0]+j-budget-1,)})

    def counts(self):
        cuts = [self.distance(z,p)[0] for p in LAYERS[0] for z in "xd"]
        for size in range(7):
            for subset in itertools.combinations(cuts,size):
                self.add({(M-2*L-2*W+6-size,)} |
                         {(W-1-k,) for k in subset})

    def leaf_bounds(self,node):
        key=id(node)
        if key not in self.pending:
            tag,kids=node
            if tag=="no":
                bounds=[(kids,0)]
            else:
                bounds=[(terms,depth+1) for child in kids
                        for terms,depth in self.leaf_bounds(child)]
            self.pending[key]=bounds
        return self.pending[key]

    def compatible(self,node,rows):
        # Necessary conditions for completing the remaining numbered rows.
        for terms,depth in self.leaf_bounds(node):
            if terms[-1][0]>=len(rows)+2*depth:
                return False
            missing=[a for i,a in terms if i>=len(rows)]
            if len(missing)>1:
                continue
            subtotal=sum(rows[i]*a for i,a in terms if i<len(rows))
            if not missing:
                if not -RADIX//2<subtotal<0:
                    return False
            else:
                # Strip constant using nearest digit before taking the sign.
                target=-((subtotal+RADIX//2)//RADIX)
                weight=missing[0]
                if target%weight or target//weight not in self.possible:
                    return False
        return True

    def match(self, node, rows):
        tag, children=node
        if tag=="no":
            try:
                value=sum(rows[i]*a for i,a in children)
            except IndexError:
                return False
            return -RADIX//2 < value < 0
        # Tags index disjunctions in a producer-specific order. Recover their
        # meaning by fitting a complete, independently justified disjunction.
        # Equalities may store either sign first. Children may be permuted.
        if not self.compatible(node,rows):
            return False
        for clause in self.by_arity.get(len(children),()):
            def assign(pending, available):
                if not pending:
                    return True
                i,*rest=pending
                for n,opt in enumerate(available):
                    for addition in (opt,) if len(opt)==1 else (opt,opt[::-1]):
                        if self.match(children[i],rows+addition):
                            if assign(rest,available[:n]+available[n+1:]):
                                return True
                return False
            first_leaves=sorted(range(len(children)),key=lambda i: children[i][0]!='no')
            if assign(first_leaves,clause):
                return True
        return False

    def accepts(self,node):
        for width in itertools.permutations(self.width):
            if self.match(node,tuple(self.base)+width):
                return True
        return False


def validate(node, stats):
    if type(node)!=list or len(node)!=2:
        raise ValueError("invalid node")
    tag, items=node
    if type(items)!=list or not items:
        raise ValueError("empty or invalid payload")
    if tag=="no":
        indices=set()
        for i,a in items:
            if type(i)!=int or i<0 or i in indices or type(a)!=int or a<=0:
                raise ValueError("invalid coefficient")
            indices.add(i)
        items.sort(key=lambda entry:entry[0])
        if sum(a for i,a in items)>=10**6:
            raise ValueError("coefficient bound")
        stats["leaves"]+=1
    else:
        if isinstance(tag,list) and len(tag)==2 and tag[0]=="late":
            tag=tag[1]
        if type(tag)!=int or tag<0:
            raise ValueError("invalid branch tag")
        stats["nodes"]+=1
        for ch in items:
            validate(ch,stats)


def run(path):
    orders=set()
    stats=Counter()
    with gzip.open(path,"rt") as f:
        for line in f:
            order,node=json.loads(line)
            if sorted(order)!=sorted(LABELS) or order in orders:
                raise ValueError("invalid or duplicate order")
            validate(node,stats)
            if not Geometry(order).accepts(node):
                raise ValueError(f"unproved order {order}")
            orders.add(order)
    if len(orders)!=5040:
        raise ValueError("missing order")
    print("accepted",len(orders),dict(stats))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("path",type=Path)
    run(parser.parse_args().path)

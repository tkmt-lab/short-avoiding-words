import Std
set_option autoImplicit false

namespace ShortAvoiding

abbrev State (m : Nat) := Option (Fin m)

def cycle {m : Nat} (hm : 0 < m) : State m → State m
  | none => none
  | some q => some ⟨(q.val + 1) % m, Nat.mod_lt _ hm⟩

/-- false reads a; true reads b. Input is read from left to right. -/
def act {m : Nat} (a b : State m → State m) : State m → List Bool → State m
  | q, [] => q
  | q, c :: w => act a b (if c then b q else a q) w

def chainEdges {m : Nat} (a : State m → State m) (xs : List (Fin m)) : Prop :=
  ∀ (i : Nat) (hi : i < xs.length),
    a (some (xs[i]'hi)) =
      if hn : i + 1 < xs.length then some (xs[i + 1]'hn) else none

def extra {m : Nat} (x : Fin m) (u v : List (Fin m)) (q : Fin m) : Prop :=
  q ≠ x ∧ q ∉ u ∧ q ∉ v

/-- The exact main-two-cycle and two-chain structural hypotheses. -/
def twoChains {m : Nat} (a : State m → State m) (x : Fin m)
    (u v : List (Fin m)) : Prop :=
  a none = some x ∧ a (some x) = none ∧
  1 ≤ u.length ∧ u.length ≤ v.length ∧ 2 ≤ v.length ∧
  u.Nodup ∧ v.Nodup ∧ x ∉ u ∧ x ∉ v ∧
  (∀ q, q ∈ u → q ∉ v) ∧ chainEdges a u ∧ chainEdges a v ∧
  (∃ p q, extra x u v p ∧ extra x u v q ∧ p ≠ q) ∧
  (∀ z, extra x u v z →
    (∃ w, extra x u v w ∧ a (some z) = some w) ∧
    (∃ p, extra x u v p ∧ a (some p) = some z ∧
      ∀ q, extra x u v q → a (some q) = some z → q = p))

/-- Statement-level transcription of Theorem 1.1. No proof is supplied. -/
def MainTheoremStatement : Prop :=
  ∀ (m : Nat) (hm : 0 < m) (a : State m → State m) (x : Fin m)
      (u v : List (Fin m)),
    twoChains a x u v →
      ∃ w : List Bool, w.length ≤ 2 * m ∧
        ∀ q : State m, act a (cycle hm) q w ≠ none

/- This is deliberately a proposition definition, not an axiom or proved theorem.
The longer-cycle compiled result requires the canonical residual predicates;
those 51 predicates are not formalized in this L1 file. -/
end ShortAvoiding

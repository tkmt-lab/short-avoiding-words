# Statement-level Lean material

`Challenge.lean` defines `ShortAvoiding.MainTheoremStatement` as a proposition. It uses only Lean's standard `Std` import. No axiom, placeholder proof, `sorry`, or theorem proof is introduced. `Solution.lean` records that no solution is supplied. Python verification does not require Lean.

The following describes the intended transcription, not a reviewed semantic correspondence. The state type is `Option (Fin m)`, with `none` as * and `some q` in C. Letter b is the successor modulo m on C and fixes *. Two disjoint nonempty lists describe the incoming chains in their root-to-terminal order; the long list has length at least two. The remaining set is defined as the complement of x and the two lists, contains two distinct points, and a acts bijectively on it. The main cycle is none↔some x. The conclusion quantifies a left-to-right word of length at most 2m that avoids none from every state. Synchronization is not added as a premise.

This is L1 statement material for Theorem 1.1, not a formal proof. Only syntax/type checking has been performed. Semantic correspondence between this draft and the mathematical claim has not been reviewed; authoring notes are not a correspondence acceptance. The longer-cycle compiled Proposition 7.1 is not translated into Lean because its exact 51 residual predicates remain in the canonical technical supplement. Their prose definitions and dependencies must not be replaced by an unconstrained residual parameter and called a formalization.

`claim-correspondence.json` distinguishes this main-statement draft from the unformalized compiled result and unattempted L2/L3. `comparator.json` records that no proof comparison is runnable; `formalization.yaml` records provenance and scope. No independent-kernel acceptance is claimed. This material does not meet L1 semantic-correspondence acceptance requirements.

If Lean 4.35.0 is already installed, statement syntax can be checked with `lean formal/Challenge.lean` from the packet root. This command does not prove the defined proposition and is not part of `verify.py`. No third-party package or toolchain download is needed by the default verification command.

These files are retained as optional statement material in release 1.0.0 (the retention choice was fixed on 5 November 2026). They are optional statement material, and do not satisfy a semantic-correspondence or formal-proof acceptance gate.

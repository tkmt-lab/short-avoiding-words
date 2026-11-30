# Short avoiding words for binary automata with a fixed state and a cyclic complement

Version **1.0.0** · Candidate for **2026-12-01** · [Repository](https://github.com/tkmt-lab/short-avoiding-words)

When the main cycle has length two, the binary automata described below admit a word of length at most 2n−2 avoiding the distinguished state. The longer chain and the set of additional-cycle states must each contain at least two states. The construction allows nonsynchronizing automata.

First run (Python 3.11+, standard library only):

```sh
python3 -B verify.py
```

Expected output excerpt (fields from the full JSON receipt):

```json
{"status": "PASS", "small_replay": {"maps": 24600, "rows": [{"m": 6, "max_avoid_length": 9}, {"m": 7, "max_avoid_length": 10}, {"m": 8, "max_avoid_length": 12}]}}
```

The state set is `Q={*}⊔C`, with `|C|=m` and n=m+1. Letter b fixes the distinguished state `*` and cycles C. Letter a has rank n−2 and exactly three preimages of the star, all in C. Its functional graph has a main cycle of length r+1 through the star, two incoming chains of lengths 1≤l≤L and additional cycles. E is the set of states on the additional cycles, e=|E| and m=r+l+L+e. Words act from left to right.

**The main structural theorem:** if r=1, e≥2, and L≥2, a word of length at most 2m=2n−2 avoids `*`. This holds for every cyclic placement and every permutation on E, without assuming synchronization. The cases l=1 and l≥2 have prose proofs in Sections 4 and 5 of the [paper](paper.pdf) ([TeX](paper.tex)). Every q∈C already has an avoiding word of length at most m.

For a longer main cycle, Section 6 gives explicit sufficient contact conditions. Under synchronization, Proposition 7.1 assembles the inherited partial result outside the residual family R_new. Its full definition retains 46 catalogue predicates, four additional conditions, and one same-cycle condition. [Technical Supplement, version 1.1](TECHNICAL-SUPPLEMENT.md) and its [source map](TECHNICAL-SOURCE-MAP.json) identify the exact inherited contexts and proof dependencies. Keep those files and `inputs/frozen/` with the PDF.

Section 7 introduces Ω, the strongly connected, synchronizing members of the stated class with r≥2, l≥2 and e≥2. An actual core fixes the ordered placement of the main cycle and both chains. The permutation on the remaining states E is chosen separately. Section 8 opens with the definition of w=m−A_E and the one-state cost bound A_E. Every actual core and every permutation on E satisfy at least one of K4, K5, J_E, L_WEIGHTED_EARLY and E_TAIL_P1 in each domain below.

- **Theorem 8.** For r=l=2, integers L≥8, 2L+4≤m≤3L−1 and w=m−A_E≥2, counting and projection give a necessary seven-point system. The projection and omitted alternatives were derived from the definitions with a condition table that included some of the reasons. The later comparison to specific omissions was non-blind. A separate integer checker covers all 5,040 orders and 8,169 leaves.
- **Two longer chains.** For r=2, 3≤l≤L and e=m−2−l−L≥2, the result holds for all admissible m. An independent reader checked the mapping from actual cores to M1–M8 row by row with the proposed argument visible. A full independent derivation from definitions alone remains undetermined. A solver-independent checker accepts 40,320 orders in each width and three common roots (80,643 roots and 162,831 leaves).

The two proofs, certificate files and packet-relative replay commands are listed in [VERIFY.md](VERIFY.md).

The saved results restrict unresolved residual members to m≥16, and the numerical R2-A subbranch to m≥29. The m≤13 calculation rules out a 2m violation in a containing set; the m=14,15 and numerical m=28 core classifications instead rule out residual membership in those finite domains. These are distinct statements. A residual member would not automatically be a counterexample to the bound.

The complete [claims and boundaries](claims.json) distinguish prose results, inherited dependencies, finite replays, and integrity checks. [日本語](README.ja.md).

## Scope of the checks

The script uses only the standard library and no network. It leaves the checkout unchanged and refuses extra or altered packet files. It checks the manifest, 99 fixed source snapshots, all 46 predicate/source correspondences, seven source-section locator sets, the saved finite tables, and seven saved maximum-word witnesses. It then reproduces all 24,600 normalized maps of Theorem 1.1 with r=1, 1≤l≤L, L≥2, e≥2 and m=6,7,8 (x=0, identifying exchanged chains only when equally long) using forward subset-image BFS, including every E permutation and without filtering by synchronization. Three negative controls check rejection of an unavoidable target and damaged in-memory reference data. [Commands, expected values, and resource limits](VERIFY.md).

For the large enumerations the verifier checks saved table arithmetic, hashes and witnesses. The small replay does not reach the late O2 double-contact branch.

The manuscript has had no human peer review. The [Lean statement](formal/README.md) has been type-checked. Its semantic correspondence remains unreviewed and it contains no proof. The general conjecture and residual family remain open. [Verification record](VERIFICATION-RECORD.md).

A [standalone TeX source](paper-standalone.tex) includes all three appendix inputs for readers receiving only the manuscript. It expands the same sources used for the PDF.

## Sources and acknowledgements

[Kisielewicz, Kowalski, and Szykuła, *Experiments with Synchronizing Automata* (CIAA 2016), Conjecture 5](https://arxiv.org/abs/1607.04025v1) formulate the strongly connected synchronizing 2n−2 avoiding-state question. [Szykuła's avoid-or-compress bounds](https://arxiv.org/abs/1702.05455v5) provide the general quadratic comparison; [Berlinkov, Ferens, and Szykuła](https://arxiv.org/abs/1704.08233v4) develop the relevant preimage problems. [Ferens, Szykuła, and Vorel, *Lower Bounds on Avoiding Thresholds* (2021)](https://doi.org/10.4230/LIPIcs.MFCS.2021.46) supply linear extremal examples and Conjecture 13's stronger target, with finite exceptions and their trivial extensions. Their rank-n−1 example does not establish sharpness for the present rank-n−2 class. I am grateful for their formulation of the problem, comparison bounds, and examples, which make this work possible.

The historical fixed input `inputs/frozen/README.md` retains an earlier mistaken author list. The correct attribution above supersedes it; [historical-source corrections](HISTORICAL-SOURCE-NOTES.md) identify the exact occurrence while recording the original and public-edition fingerprints in SOURCE-EDITION.json.

The author is Tatsuhiko Takimoto, an independent researcher. AI tools assisted exploration, implementation, checking, and drafting; the author is responsible for the manuscript. The bounded literature comparison is not an exhaustive priority determination. Research contact: research@tatsuhikotakimoto.com. [Provenance](PROVENANCE.json), [citation metadata](CITATION.cff), and [license](LICENSE).

Packet version 1.0.0, scheduled for 1 December 2026, contains manuscript v1.1 with the December supplement. Assembly history is recorded in [VERIFICATION-RECORD.md](VERIFICATION-RECORD.md). Project-owned code is Apache-2.0; original text, paper, and generated records are CC-BY-4.0. Cited external papers and software are not redistributed.

# Short avoiding words for binary automata with a fixed state and a cyclic complement

**Tatsuhiko Takimoto** (independent researcher)

Version 1.0.0 — 2026-12-01. DOI: —.

Take n = m+1 states, one distinguished state `*`, and two letters: b fixes `*` and cycles the other m states, and a has rank n−2 with exactly three preimages of `*`. The [paper](packet/paper.pdf) ([LaTeX source](packet/paper.tex)) shows that when the main cycle has length two, at least two states lie on additional cycles and the longer incoming chain has length at least two, a word of length at most 2n−2 avoids `*`. This holds for every cyclic placement and every permutation on the additional-cycle states, without assuming synchronization.

For longer main cycles the paper gives explicit sufficient contact conditions. Under synchronization it assembles an inherited partial result outside a stated residual family, and for the strongly connected synchronizing class Ω it adds two coverage results for r = 2 (Section 8): one for r = l = 2, L ≥ 8, 2L+4 ≤ m ≤ 3L−1 and w ≥ 2, and one for 3 ≤ l ≤ L and e ≥ 2 at all admissible m. The Python verifier replays all 24,600 small maps with m = 6, 7, 8 and checks the saved larger records and two integer certificates (5,040 orders and 80,643 roots).

Not claimed: the general case and the residual family, the general avoiding-word conjecture, fixed-type SMT results, a full independent derivation of the r = 2 mapping from the definitions alone, a proof certificate for arbitrary size or a machine-checked proof (the Lean statement is unreviewed and contains no proof), an exhaustive priority determination, and human peer review. See [`packet/claims.json`](packet/claims.json) for each claim and its boundary.

## Contents

- [`packet/`](packet/): the distributed packet, unchanged: paper, verifier, saved evidence and certificates, [claims](packet/claims.json), [verification record](packet/VERIFICATION-RECORD.md), [technical supplement](packet/TECHNICAL-SUPPLEMENT.md), and a [Japanese README](packet/README.ja.md).

## Reproduce

The commands are in [`packet/VERIFY.md`](packet/VERIFY.md). From the `packet/` directory, with Python 3.11 or later (standard library only; no compiler, LaTeX or network):

```bash
python3 -B verify.py
python3 -B evidence/seven/check.py evidence/seven/certificate.jsonl.gz
python3 -B evidence/eight/verify.py evidence/eight/certificate.jsonl.gz
```

The first command checks every packet file against `packet/MANIFEST.json`, replays the small maps and checks the saved tables; the others check the two integer certificates. The optional PDF rebuild (pdfLaTeX and Poppler) is described in `packet/VERIFY.md`. The workflow in [`.github/workflows/verify.yml`](.github/workflows/verify.yml) runs the three commands above.

## Authorship and AI assistance

Tatsuhiko Takimoto is the author and is responsible for the manuscript. AI tools assisted exploration, implementation, checking and drafting. The bounded literature comparison is not an exhaustive priority determination. The problem formulation, comparison bounds and examples are due to Kisielewicz, Kowalski and Szykuła; Szykuła; Berlinkov, Ferens and Szykuła; and Ferens, Szykuła and Vorel, as cited in the paper and in [`packet/README.md`](packet/README.md).

## License

Code and CI: Apache-2.0. Article, original text and data: CC BY 4.0. See [LICENSE](LICENSE) and the full license texts [Apache-2.0.txt](Apache-2.0.txt), [CC-BY-4.0.txt](CC-BY-4.0.txt). Cited third-party publications are not redistributed.

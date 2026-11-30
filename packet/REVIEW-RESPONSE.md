# Blind-review corrections, 5 November 2026

The cloud review read the paper and PDF after mandatory workspace guidance; it knew the O1/O2 conclusion from STATUS, without using it as evidence. It was not fully blinded to that conclusion. Its scoped independent m=6..8 check found no counterexample, but its assessment was corrections needed, not an unrestricted proof PASS. It did not read the supplement or repeat large computations.

| Item | Disposition |
|---|---|
| 1: early contact, L+d>=m | Adopted. Separate d>m-L by integrality from equality; maximal-gap equality puts all vacancies in one gap, so T is an interval and a terminal has preceding gap one, contradicting g*=d. |
| 2: rejected point R-1 | Adopted. At most one rejection per translate, valid points at least R, and absence of zero excludes wrapping; the rejected component start is R-1. |
| 3: order-three safe contact | Adopted. For z in T outside P=x+{0,t,2t}, choose 1<=k<=t-1 congruent to x-z mod t. Then z+k is in P and k is not unsafe. O2 cites the same formula. |
| 4: shared support count | Adopted. State 3S<=N+ell+3 before O1/O2, counting a baseline per support position, at most ell safe extras and three unsafe extras. Cite it in both cases. |
| 5: d=1 terminal order | Adopted. No vacancies and q-1=x outside T force q=1; p-q=L-1 gives p=L and x=0. |
| Abstract | Adopted. Explicit supplementary-proof and reported finite-map/core dependencies for the residual cutoffs; synchronization stated for the compiled result. |
| Proposition 7.1 | Explicit dependency route adopted. Appendix C names Technical Supplement v1.1, its Markdown entry, source map, INPUTS.json and linked fixed proofs, with relevant sections and a four-step assembly outline. The full 46+5 technical proofs stay in that identified bundle. |
| Standalone TeX | Adopted. paper-standalone.tex expands the three appendix inputs exactly. |
| Linux | Actual 3.11.18/3.12.3/3.13.18 PASS tied to the tested earlier MANIFEST and bundled report. Hosted CI not run; that editorial snapshot was not rerun on Linux; see VERIFICATION-RECORD.md for the later text revision. |
| L1 | Retained as optional syntax/type-checked statement material (choice fixed on 5 November 2026). Semantic correspondence to the mathematical claim has not been reviewed. |
| Authors | Confirmed from arXiv v1 metadata: Andrzej Kisielewicz, Jakub Kowalski, Marek Szykuła. Current text is correct. Historical frozen README error is explicitly corrected in HISTORICAL-SOURCE-NOTES.md without rewriting its bytes. |

No explanation request is rejected. The dependency alternative identifies full proofs and exact version rather than duplicating the entire collection. All 99 fixed sources, canonical predicates, finite tables and algorithms remain unchanged. Only the existing packet verifier's prescribed fixed domain is replayed; no new search, large enumeration, model, agent or publication action occurs. These edits are author-side and not independent acceptance. The optional L1 statement material was retained on 5 November 2026; no semantic or proof acceptance was given.

## Release-edition follow-up, 6 November 2026

The preceding dispositions describe the 5 November revision. Public evidence records have since received a versioned editorial transformation, documented in SOURCE-EDITION.json; the original research snapshots remain in the research repository. No mathematical or numerical claim changed. Optional Lean statement material is retained without semantic or proof acceptance.

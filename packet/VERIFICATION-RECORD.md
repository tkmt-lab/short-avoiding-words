# Verification record

## December evidence and scope

In Ω both results cover every actual core in their respective domains and every permutation on E. In each case at least one of K4, K5, J_E, L_WEIGHTED_EARLY and E_TAIL_P1 holds.

| Domain | Implication from actual cores | Integer proof |
|---|---|---|
| Theorem 8: r=l=2, integer L≥8, 2L+4≤m≤3L−1, w=m−A_E≥2 | Count all rotations and project a single maximizing origin onto seven points. A separate reader rederived the projection with the condition table and some of its reasons visible and checked the reasons for dropping alternatives. The later correspondence to particular omissions was non-blind. | 5,040 orders and 8,169 leaves |
| r=2, 3≤l≤L, e=m−2−l−L≥2, all admissible m | Independent non-blind row-by-row check of the implication from five negations to M1–M8. The derivation from definitions alone covers only part of the domain. | 40,320 orders per width and three common roots, 80,643 roots and 162,831 leaves |

The two separate Python checkers reconstruct the necessary integer constraints and check the saved arithmetic contradictions without calling a solver. The prose implications and the arithmetic replays have different evidence. Neither replay decides general residual emptiness or the original conjecture.

The original reviews at input `ac30a5feae9c58598b590ec6b417081e8342d0be` are identified below. The proof and review excerpts and their relationship to the originals are indexed in [SOURCES.json](evidence/SOURCES.json).

- MIDDLE-BAND-T8 — original review SHA256 `21e0f6f10bce358ec30f72e31e5d51ff67a7ea5407e30e712607d3ab9e92c466`.
- TWO-LONG-CHAINS — original review SHA256 `c4d55d8891f05a6340b7d3967c96bb1e3dc9bc3a62135c76fff127de54017506`.

The separate fixed-type exclusion for (r,l,L)=(2,2,5), m≥14 with the four predicates and the first-layer tail depends on an SMT translation and Z3. Section 8 uses the prose tail bound and the two integer certificates. The fixed-type SMT result is outside the eight claims.

The December revision retains all 99 mathematical and historical inputs and all nine Section 8 evidence files. Source identifiers in historical command transcripts refer to unbundled material. Use the commands in VERIFY.md to replay the distributed checks. SOURCE-EDITION.json gives the original and public fingerprints of the 99 inputs. The nine Section 8 source pairs are in evidence/SOURCES.json. PROVENANCE.json also indexes the review context and other inherited verification materials.

### Revised edition on Linux

The nine commands in VERIFY.md ran in their printed order in a fresh directory containing only the distribution. The table records the run used to prepare this entry, before refreshing the record and its manifest pins. The numerical inputs, checker sources and TeX used for the table are the distributed ones.

| VERIFY.md command | Observation | Seconds | Exit |
|---|---|---:|---:|
| 1 | 24,600 maps, maxima 9/10/12 | 2.257 | 0 |
| 2 | 24,600 maps and external receipt | 2.489 | 0 |
| 3 | 150 files | 0.137 | 0 |
| 4 | 5,040 orders, 4,392 branches, 8,169 leaves | 62.214 | 0 |
| 5 | 80,643 roots, 59,197 branches, 162,831 leaves | 8.965 | 0 |
| 6 | Build directory created | 0.007 | 0 |
| 7 | 20-page first pass | 0.831 | 0 |
| 8 | 20-page second pass | 0.752 | 0 |
| 9 | 20 page images | 2.199 | 0 |

Both PDFs contain 466,524 bytes with SHA-256 `67948c1c9f306555121e4e982411716ed529ec7ae7f72eace7cd6c1f2578d4c5`. Direct byte comparison succeeded. The nine commands include the two certificate checkers. The 24,600 maps are the normalized Theorem 1.1 maps with r=1, 1≤l≤L, L≥2, e≥2 and m=6,7,8. The enumeration fixes x=0, identifies exchanged chains only at equal lengths, and takes every permutation on E without filtering for synchronization.

### Offline commands and observations for the preceding December candidate

Each run started with a new directory containing a copy of the packet. A Linux mount namespace exposed that read-only copy and the installed system tools. The research checkout was absent and a separate network namespace had no external interface. Commands ran sequentially. System reports: Linux 6.18.57 x86_64 GNU/Linux; Python 3.13.5. The PDF was built with pdfLaTeX and rendered by Poppler.

| Packet-relative command | Result | Elapsed (s) | Exit |
|---|---|---:|---:|
| `mkdir -p /tmp/short-avoiding-paper-build` | Empty external build directory | 0.006 | 0 |
| `env SOURCE_DATE_EPOCH=1795392000 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/short-avoiding-paper-build paper.tex` | Fresh PDF and cross-reference file | 0.539 | 0 |
| `env SOURCE_DATE_EPOCH=1795392000 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/short-avoiding-paper-build paper.tex` | Resolved references | 0.485 | 0 |
| `pdftoppm -r 60 -png /tmp/short-avoiding-paper-build/paper.pdf /tmp/short-avoiding-paper-build/page` | 20 page images | 1.763 | 0 |
| `pdftotext -layout /tmp/short-avoiding-paper-build/paper.pdf /tmp/paper.txt` | Extracted text, including Section 8 and the AI disclosure | 0.108 | 0 |
| `uname -srmo` | Kernel and architecture | 0.007 | 0 |
| `python3 -V` | Interpreter version | 0.005 | 0 |
| `python3 -B verify.py --manifest-only` | 150 files, size and SHA256 only | 0.078 | 0 |
| `python3 -B verify.py` | 24,600 maps regenerated | 1.898 | 0 |
| `python3 -B verify.py --budget-seconds 60 --output /tmp/short-avoiding-words-receipt.json` | 24,600 maps regenerated and external receipt saved | 1.903 | 0 |
| `python3 -B evidence/seven/check.py evidence/seven/certificate.jsonl.gz` | 5,040 orders and 8,169 leaves | 43.767 | 0 |
| `python3 -B evidence/eight/verify.py evidence/eight/certificate.jsonl.gz` | 80,643 roots and 162,831 leaves | 6.777 | 0 |

At m=6,7,8 the small-domain replay counted 120, 1,800 and 22,680 maps with maximum avoiding lengths 9, 10 and 12. The large inherited enumerations were checked against their saved tables. Hash-only mode performed no enumeration.

Certificate output:

~~~text
accepted 5040 {'nodes': 4392, 'leaves': 8169}
{'no': 162831, 'D0': 1, 'D1-narrow': 1, 'D1-wide': 1, 'narrow': 40320, 'clause': 59197, 'wide': 40320}
~~~

For that earlier December candidate, the rebuilt PDF matched its distributed PDF byte for byte (SHA256 64a88994cd8eba34898fd40fc8cdc3b27bb624dc9776fc35b3f7fca0eb8f3a0b). A contact-sheet inspection of every page and text extraction covered the new statements and both proof boundaries. See [PDF validation](pdf-validation.json).

The timings above precede insertion of this record. The final packet is sealed by MANIFEST.json. Its separate fresh-copy replay is identified in the delivery report.

## November packet history

The main two-cycle theorem and the longer-cycle sufficient conditions are prose arguments. The compiled partial result depends on the full technical supplement and fixed source arguments. The default Python command replays a bounded small domain and checks saved records. No arbitrary-size proof certificate, blind derivation, residual emptiness, or human peer review is claimed.

The manuscript is version 1.1; this distribution packet is version 1.0.0. `PROVENANCE.json` pins the manuscript bytes and retained sources. `INPUTS.json` pins 99 public-edition mathematical and review records; original fingerprints and transformations are preserved in SOURCE-EDITION.json. The exact current predicate specification is entered through `TECHNICAL-SUPPLEMENT.md`, rather than superseded intermediate residual tables. Dates and implementation history belong here instead of in the mathematical body.

## Prior review and independent checks

The O1 and O2 source arguments received separate prose review and implementation checks before the English manuscript. Subsequent reviews examined designated structural, small-radius, local-obstruction, and numerical branches. Those scoped checks are not a blanket certification of all longer-cycle mathematics. The earlier compiled-result review also regenerated all seven complete-map rows through m=13, totaling 1,520,830,080 maps. Six rows used unrestricted subset-preimage search and one used legal-preimage search with the same mathematical shortest-suffix reduction as the paper. The legal/unrestricted algorithms agreed on smaller controls. This was a separate generation and implementation, but not a forward-BFS duplication of every target map. The original large-core classifications have separate literal-set checks on stated controls and boundary cases, not two complete billion-core replays.

A later first reader began with the manuscript TeX and all 17 PDF pages, before consulting four free primary sources and writing the small forward checker. That checker used full-state forward subset-image BFS, without importing the research inverse graph. It tested the normalized maps of Theorem 1.1 with r=1, L≥2, e≥2, 1≤l≤L and m=6,7,8:

| m | Maps | O1 | O2 | Maximum shortest length |
|---:|---:|---:|---:|---:|
| 6 | 120 | 120 | 0 | 9 |
| 7 | 1800 | 1440 | 360 | 10 |
| 8 | 22680 | 15120 | 7560 | 12 |

The total is 24,600 maps, including all E permutations and no synchronization filter. Fixing x=0 is cyclic conjugation; equal-length chain names are identified. The negative control with identity a has no avoiding word for the distinguished state. The saved reference is `data/small-reference.json`. This range does not exercise the late O2 double-contact branch, whose necessary counting conditions require m≥11. The reviewer read the prose argument before checking it; this was not blind independent derivation.

That review requested fuller endpoint/equality/no-wrap explanations and a stable supplement entry point. Version 1.1 adopted all requested and optional edits. A separate follow-up reader checked the revised explanations, the seven exact source-section locator sets for K11/K21/K22/K28, the 46 source correspondences, relative links, unchanged 99 snapshots, and the revised PDF. Its PASS was restricted to those corrections and correspondences. It did not independently reprove every technical dependency or rerun the large searches. The saved follow-up document audit is `data/review13.json`.

## Packaging changes and verifier independence

The original packet copied the paper PDF and four TeX files from manuscript v1.1; the 5 November blind-review revision changes the paper and dependency explanation in both copies, with derivative fingerprints in PROVENANCE.json. The technical entry point changes only its final internal provenance-ledger pointer to this packet's PROVENANCE.json. Canonical mathematical source snapshots, predicate definitions, bounds, and finite tables remain unchanged.

Packaging has read and adapted the prior forward checker. `verify.py` therefore reproduces an existing check, rather than adding a newly independent implementation. It removes platform-specific resource handling and internal output paths, uses a cooperative wall-time budget, standard-library code only, and stdout or a new external receipt. It verifies file coverage before and after execution and writes no bytecode into the checkout.

The large-run records are integrity-checked and arithmetically reconciled with all 18 printed finite rows. Seven saved maximum-word witnesses are executed directly. These operations do not repeat the heavy map/core generation, certify its completeness, or establish residual emptiness.

## Statement-level material

`formal/Challenge.lean` is a draft transcription intended for Theorem 1.1 using only Std; it has been type-checked, but semantic correspondence with the mathematical claim has not been reviewed and no theorem proof is supplied. The compiled Proposition 7.1's 51 residual predicates are not translated into Lean. `formal/claim-correspondence.json` records type checking only and explicitly unreviewed semantic correspondence, with L2/L3 unattempted. No comparator or independent-kernel proof acceptance is claimed. Compilation of a proposition definition is a syntax/type check only. The retained statement material does not satisfy semantic-correspondence or formal-proof acceptance requirements.

## Reproduction environments

The CI configuration covers Linux and macOS with Python 3.11 and 3.13, but hosted CI has not run: no push or external publication action is part of preparing this packet. The initial clean-clone check on macOS 26.6.2 arm64 with Python 3.14.7 passed in 1.15 seconds (1.11 seconds inside the verifier). The clone was clean before and after, no bytecode appeared, and deliberately changed/unlisted files were rejected. The final sealed-clone check and its exact manifest hash are recorded in the accompanying packaging report. The 5 November cloud Linux check is recorded in [the fixed Linux report](checks/linux-2026-11-05/REPORT.md): Python 3.11.18, 3.12.3 and 3.13.18 all passed against input MANIFEST.json SHA-256 9be9a7298f8e58c0aa092d5db419eeed79548d971b967ae701d4021b6b043891. It also checked an unchanged checkout and absence of bytecode. This is an actual Linux execution, separate from hosted CI, which remains unexecuted. That earlier editorial revision was checked locally; see the dated revision history below for the current Linux check.

## Literature and responsibility

The paper identifies Kisielewicz–Kowalski–Szykuła's CIAA 2016 Conjecture 5 correctly and distinguishes it from the later stronger Ferens–Szykuła–Vorel Conjecture 13. The source-specific hypotheses and finite-exception qualification are retained. The literature comparison is bounded and does not establish priority. AI tools assisted the work, and the named author is responsible for the manuscript. Preparing this packet does not publish it, mint a DOI, or authorize contact with cited researchers.

## Next-29 editorial revision (5 November 2026)

Input e985a8a95. Review report SHA-256 e1b9074edcc0f93096eaf04b8d532345171b113fec61d5a8f4cddf97b64e8755. That review saw mandatory status information and excluded supplementary proofs and large-run recertification. REVIEW-RESPONSE.md records every disposition. Five intermediate arguments, abstract dependencies and Appendix C's versioned dependency/assembly outline are added. Standalone TeX expands the same appendices. Theorem, predicates, finite tables and residual definition are unchanged.

The fixed cloud Linux report SHA-256 is 23df631e70353446de31a0ceaa87a9f7ed6d595134c532bfc9a15ad361199c19: Python 3.11.18, 3.12.3 and 3.13.18 PASS against MANIFEST.json SHA-256 9be9a7298f8e58c0aa092d5db419eeed79548d971b967ae701d4021b6b043891. This actual earlier-snapshot run is not hosted CI or a Linux rerun of the present revision. Current fresh-copy local replay is recorded in the handoff report.

On 5 November 2026 the files were retained as optional type-checked statements. Semantic correspondence to the mathematical claims has not been reviewed; authoring intent is not correspondence acceptance. L2/L3 and proof acceptance are unattempted. The 5 November retention choice was to include that explicitly unaccepted optional material. Python replay establishes neither semantic correspondence nor a Lean proof.

Current attributions are Kisielewicz, Kowalski and Szykuła. HISTORICAL-SOURCE-NOTES.md explicitly corrects the old frozen README attribution; fixed input bytes remain intact. Operations are author-side document checks and the required fixed-domain replay, with no new scientific search, heavy enumeration, external transmission, push, toolchain install or agent.

## Release evidence edition, 6 November 2026

Release 1.0.0 is described here as scheduled for 23 November in the November candidate. On 6 November the internal paths and operational decisions in the evidence copies were replaced with public references or mathematical provenance. The source arguments, quantifiers, numerical records, and verifier algorithm were not changed. SOURCE-EDITION.json maps every original input fingerprint to the public edition. Historical PASS and byte-match statements above refer to their dated original editions, not a new review of the edited bytes. The release-edition Linux fresh-copy replay is recorded in the research handoff report. Optional Lean statements are retained with no semantic-correspondence or proof acceptance.

## Appendix B computation history

The inherited large computations were not rerun to prepare the manuscript or this text revision.

A separate component generator and forward subset search agreed with inverse search on all 40,320 maps of the $m=9$ control. All 60 unit-maximizing maps were also checked by forward shortest search and direct execution of the saved word. A later separate implementation regenerated all seven target rows and recovered the same counts and maxima. Six rows used unrestricted subset-preimage search; the $r=3$ row used legal inverse search with the same shortest-suffix reduction as Lemma~\ref{lem:inverse}. That last implementation was compared with unrestricted search on the $m=10,11$ controls. This is a separate complete recomputation, but not a forward-search duplication of every target map.

The finite core code used integer bit sets. A separate literal-set implementation checked all 20,160 cores of the $m=9$ control and the first 1,000 cores of each $m=14$ tuple. All 453 cores classified by $J_E$ at $m=14,15$ were saved and separately checked, as was the last $m=15$ core. These checks do not constitute two complete enumerations of the billion-core domains.

The first 1,000 cores of this last enumeration were compared with a separate generator and $K4$ implementation.

## Reader-facing text revision, 6 November 2026

Editorial edition textfix-2026-11-06 keeps release 1.0.0, manuscript 1.1 and the then-planned date of 23 November 2026. The question and contribution precede the first run in both READMEs. General literature thanks remain in the READMEs; the paper retains citations and comparisons. Appendix B computation history is collected above. Claim boundaries and optional Lean limitations are unchanged. The named author remains Tatsuhiko Takimoto (滝本竜彦).

On 5 November 2026 the review packet was assembled without assigning a DOI or creating the public repository. This revision is checked on Linux with the fixed 24,600-map replay and saved-table checks; large enumerations and Lean compilation are not rerun. The dated Linux report above concerns its earlier snapshot. Hosted CI remains unexecuted.

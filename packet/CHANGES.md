# December candidate changes

The baseline is the November packet at input ac30a5feae9c58598b590ec6b417081e8342d0be. Its MANIFEST.json SHA256 is 5fde6a7309f4483661a4488e841a7ddf08b45fcd50e7853b86cdcdea9320a18f. Its 139 listed files matched in both length and SHA256 before editing. Packet version 1.0.0 follows the planned first release. The manuscript is v1.1 with a December supplement.

| Section 8 claim | Candidate decision | Basis |
|---|---|---|
| Theorem 8, middle band | Include for r=l=2, L≥8, 2L+4≤m≤3L−1 and w≥2 in Ω | Prose count and seven-point projection, review of omissions, and the complete seven-point certificate |
| Both chains of length ≥3 | Include for r=2, 3≤l≤L, e=m−2−l−L≥2 in Ω | Independent non-blind row review of M1–M8 and solver-free arithmetic check. A full independent derivation from the definitions alone remains undetermined. |

Both statements quantify over actual cores and every E permutation. They assert coverage by K4, K5, J_E, L_WEIGHTED_EARLY or E_TAIL_P1. Results outside the stated domains, fixed-type SMT conclusions and general residual emptiness are outside these additions.

## File differences from the November packet

The two TeX sources and paper.pdf add the statements, their evidence and the mathematical argument in Section 8. Both READMEs and claims.json identify the result and review method for each domain. VERIFY.md gives the reader commands. VERIFICATION-RECORD.md and pdf-validation.json distinguish the Linux replay and display checks from historical checks. Citation, archival and catalogue metadata identify the candidate, and PROVENANCE.json retains prior fingerprints. The files under evidence/ give the first-layer definition, proof and review texts, two certificates, two independent checkers and source fingerprints. MANIFEST.json covers every other distributed file including this change record.

### Changed

- `.zenodo.json`
- `CHANGELOG.md`
- `CITATION.cff`
- `MANIFEST.json`
- `PROVENANCE.json`
- `README.ja.md`
- `README.md`
- `VERIFICATION-RECORD.md`
- `VERIFY.md`
- `catalog-entry.json`
- `claims.json`
- `paper-standalone.tex`
- `paper.pdf`
- `paper.tex`
- `pdf-validation.json`

### Added

- `CHANGES.md`
- `evidence/E_TAIL_P1.md`
- `evidence/SOURCES.json`
- `evidence/eight/MAPPING.md`
- `evidence/eight/REVIEW.md`
- `evidence/eight/certificate.jsonl.gz`
- `evidence/eight/verify.py`
- `evidence/seven/PROOF.md`
- `evidence/seven/REVIEW.md`
- `evidence/seven/certificate.jsonl.gz`
- `evidence/seven/check.py`

No baseline file was removed. The 99 frozen input records, original small-domain replay code, inherited claim boundaries and optional Lean material are retained.

## Revision after the December prepublication check

The abstract and both introductions now specify the ambient class, normalization and quantifiers. Section 6 separates pair elimination from the prefix needed to avoid the star. Section 8 gives the first-layer tail and identifies the origin used by each projection. The review records distinguish the mathematical implication from integer replay and record what was visible during each comparison. The historical author correction points to the public evidence text. The source inventories track the edited evidence and the fingerprints of its originals. The manuscript, standalone source, appendices and PDF use distribution 1.0.0 and inherited technical supplement 1.1.

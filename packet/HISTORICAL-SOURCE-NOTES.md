# Correction for historical source snapshots

The conjecture's original authors are **Andrzej Kisielewicz, Jakub Kowalski, and Marek Szykuła**, *Experiments with Synchronizing Automata* (CIAA 2016), Conjecture 5. The author list was checked against the [fixed original arXiv v1 metadata](https://arxiv.org/abs/1607.04025v1) on 5 November 2026.

`inputs/frozen/README.md`, line 10, preserves the earlier incorrect phrase “Kari–Kisielewicz–Szykuła”. Read that attribution as corrected to Kisielewicz–Kowalski–Szykuła. The snapshot is historical evidence, not the current bibliography, and retains the quoted attribution error in this public evidence edition. INPUTS.json pins the public edition; SOURCE-EDITION.json preserves the original fingerprints and transformations.

`inputs/frozen/novelty-2026-11-05/REPORT.md`, line 13, already records this same correction and quotes the former wording to explain it. Current paper, bibliography, summaries and acknowledgements use the correct three authors. An old quoted error or an audit rejection token is not a competing author attribution.

## Fingerprints from the earlier evidence edition

The November 5 review receipt in `data/review13.json` preserves the original review and the later correspondence to the evidence edition at commit `e16877bc92458ad78c10125a6c0b185f78834d11`. Paths below start at that commit's packet tree `a91328758b28c10e8fd197d2a63365716a9c87b1`. Each of the seven `section_groups[].sha256` values names its row's `snapshot`. The 32 keys of `public_edition_source_hashes` are paths in that tree. The `canonical_catalogue_sha256` value names `inputs/frozen/next21/CONDITION_CATALOG.md` in the same tree.

In `inputs/frozen/next21/CLAIM_REGISTRY.json`, the following unbundled records each carry two fingerprints. Their `historical_sha256` identifies the original at the registry's `input_commit`. Their `sha256` identifies the corresponding file in the earlier packet tree above. For records whose `source` names a bundled path, `sha256` identifies the file distributed here.

| Registry source | Path in the earlier packet tree |
|---|---|
| `source-id-855db935ca097469` | `inputs/frozen/next9/FAMILY.md` |
| `source-id-2de56a3e34b38216` | `inputs/frozen/next9/REDUCTION.md` |
| `source-id-7cd794665a9969a6` | `inputs/frozen/next10/PROOF.md` |
| `source-id-b4b2b873965a0470` | `inputs/frozen/next10/PROOF.md` |
| `source-id-7623c52e02287000` | `inputs/frozen/next11/PROOF.md` |
| `source-id-d3aa3298f663c479` | `inputs/frozen/next12/PROOF.md` |
| `source-id-3703d7689fcfa3aa` | `inputs/frozen/next10/PROOF.md` |
| `source-id-ac5865ac84b2a12d` | `inputs/frozen/next13/PROOF.md` |
| `source-id-83fb4e9f2957464a` | `inputs/frozen/next12/PROOF.md` |
| `source-id-6e02dacbd545bb52` | `inputs/frozen/next14/PROOF.md` |
| `source-id-d84761c2675f09c8` | `inputs/frozen/next10/PROOF.md` |
| `source-id-260b0d7555be80c8` | `inputs/frozen/next11/PROOF.md` |
| `source-id-a6228f7c943900a1` | `inputs/frozen/next12/PROOF.md` |
| `source-id-4813d0e24f12303a` | `inputs/frozen/next13/PROOF.md` |
| `source-id-0d382348c6112363` | `inputs/frozen/next14/PROOF.md` |
| `source-id-eccc7f6b45ba6f1a` | `inputs/frozen/next15/PROOF.md` |
| `source-id-f35c7c8ef0bdf8b1` | `inputs/frozen/next9/FAMILY.md` |
| `source-id-8ce461631335565e` | `inputs/frozen/next9/REDUCTION.md` |
| `source-id-d2a3316b251fbafc` | `inputs/frozen/next17/O1_GENERAL.md` |
| `source-id-b3cce67917cd035b` | `inputs/frozen/next17/NO_DOUBLE_CONTACT.md` |
| `source-id-e0c47ffe7d86b132` | `inputs/frozen/next17/PROOF.md` |
| `source-id-9678997ebf0bb6e1` | `inputs/frozen/next16/PROOF.md` |
| `source-id-5da0d0b103b5284d` | `inputs/frozen/next17/O1_GENERAL.md` |
| `source-id-82e726d6490c7192` | `inputs/frozen/next18/PROOF.md` |
| `source-id-fdcb010b3e31f60a` | `inputs/frozen/next16/PROOF.md` |
| `source-id-4d01735c8de79d1a` | `inputs/frozen/next19/BALANCED_GENERAL.md` |
| `source-id-878081ea8b7a13bc` | `inputs/frozen/next19/C2_BOUNDARY.md` |
| `source-id-6b6bb7708c8add0e` | `inputs/frozen/next19/C2_MINIMAL_LONG.md` |
| `source-id-74201c23feb2097b` | `inputs/frozen/next19/C2_R2_COMPLETE.md` |
| `source-id-49c042f65283529d` | `inputs/frozen/next19/C2_R3_COMPLETE.md` |
| `source-id-a49fd3862b9806e3` | `inputs/frozen/next19/CYCLOTOMIC_RIGIDITY.md` |
| `source-id-594a623926de3e27` | `inputs/frozen/next19/DEPTH_CONTACT.md` |
| `source-id-56c813ce0633aef1` | `inputs/frozen/next19/GENERAL_EXTRA.md` |
| `source-id-d0bb03872ec8b857` | `inputs/frozen/next19/OPPOSITE_SHORT_ARC.md` |
| `source-id-6fe8c73f3d881cb4` | `inputs/frozen/next19/SHORT_ROOT_COMPLETE.md` |
| `source-id-5893b8fa78787fb3` | `inputs/frozen/next19/WEIGHTED_PAIR.md` |

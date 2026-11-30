# Technical supplement, version 1.1 (distribution 1.0.0)

This is the packet-relative entry point cited by the PDF. Keep this file, `TECHNICAL-SOURCE-MAP.json`, `INPUTS.json`, and the `inputs/frozen/` tree beside `paper.pdf`. The paper and this supplement together specify the compiled result; the PDF alone does not expand every inherited proof branch. The source texts in the frozen tree are in Japanese. This English entry point identifies their mathematical sections and the exact inherited contexts, without claiming that every technical proof has been translated.

The canonical predicate specification is the fixed [condition catalogue](inputs/frozen/next21/CONDITION_CATALOG.md), especially “母集合Ωと共通の記号” (common domain), “R2/R3と局所表の定義” (local contexts), and “判定式（順序固定）” (ordered predicates). It supplies all 46 rows together with their surrounding conventions. The compiled [partial theorem](inputs/frozen/next23/PARTIAL_THEOREM.md), Sections 1–6, records the full structural cases, the residual definition, and the five later conditions. The canonical catalogue SHA-256 is fixed in `INPUTS.json` and the source map; each public edition is identified by its own fingerprint.

`TECHNICAL-SOURCE-MAP.json` is the row-by-row index. Each of its 46 entries gives the predicate number and ID, the canonical catalogue section, the original proof paths and byte hashes, and, for the entries below, the specific mathematical sections. [The inclusion map](inputs/frozen/next21/INCLUSIONS.md) records how the original sufficient clauses enter the catalogue. [Root-label conventions](inputs/frozen/next21/ROOT_LABELS.md) retain the two possible short/long chain assignments. The superseded intermediate residual tables in older proof files are not alternative current definitions: use the fixed catalogue and the compiled residual definition as the entry point.

## Reading rule for all predicates

A predicate includes Ω and the common/local hypotheses of the canonical catalogue, not just the abbreviated inequality in the PDF. For L-type entries, retain the exact domain exceptions stated at the end of the catalogue. An existential inverse-operation witness must be an actual legal sequence, counted with its initial letters. Period lengths and membership in the same cycle are different conditions.

Some proofs first dispatch earlier cases and then work inside their complement. The branch descriptions below identify those earlier windows; they do not add a new universal rule replacing every Π_i by Π_i intersected with all earlier negations. Nor do they drop existing branch premises or enlarge individual sufficient conditions. The 46 canonical predicates, the five additional predicates, and the residual cutoff are unchanged from the first technical supplement.

## K11: remaining wrapped A/B/C contexts

Read the wrapped forms in the canonical catalogue together with [late root contact](inputs/frozen/next20/LATE_P1_CONTACT.md), Section 1 (the complete six-root-difference table) and Section 2 (the two cost windows). The preceding structural reductions are in [root-obstruction reduction](inputs/frozen/next20/ROOT_OBSTRUCTION_REDUCTION.md), Sections 1–4. The fixed catalogue's R2/R3 definitions and root labels remain part of the context.

For A, retain G=2d, d<g<2d, x=m−d, P₁={p,p−d,p+g}, 2d−g<p<g, p≠d. For wrapped B/C retain G=3d, d<g<2d, their respective x values and p intervals from the six-difference table. In every case r≤l, L>r, and the actual least legal root contact is the k_* in that table. The two positive windows are η≥κ, κ=k_*−G, and k_*≤r−1+max(g,l). The latter is the existing strict pair bound applied at P₁.

“Remaining wrapped” identifies the cases left after the nonwrapped/local reductions of Section 2 (A) and Sections 3–4 (B/C) of the root-obstruction proof; the R3 early-layer window is r≤d+η+1. In the numerical residual discussion after both K11 windows fail, the required inequalities are 0≤η<κ and k_*>r−1+max(g,l). Those are **failure conditions for that residual discussion**, not extra assumptions to be imposed on the positive K11 window itself. In particular, η≥0 is not silently imposed on every configuration when using the second positive window.

## K21/K22: the earlier numerical R2-B windows

Read [virtual B components](inputs/frozen/next20/VIRTUAL_B_COMPONENTS.md), Sections 1–2 and 6; [joint B contact](inputs/frozen/next20/JOINT_B_CONTACT.md), Sections 1–4; and [E-cycle phases](inputs/frozen/next20/EE_PHASE.md), Sections 1–4. The later [complete numerical B proof](inputs/frozen/next20/B_NUMERIC_COMPLETE.md), Sections 1–3, states explicitly which earlier domains it dispatches before treating the remaining common-cycle case. Its whole-domain predicate is K23; the narrower K21 and K22 are retained as inherited sufficient clauses.

The starting context is numerical wrapped R2-B: 2≤r=l<L, e≥2, G=3d, d<g<2d, x=m−d, P₁={p,p−d,p−2d}, d<p<g, η≥0. Before the phase branch, the following earlier cases have been dispatched:

1. d∈P_r (K17 / joint B contact).
2. r≤d+η+1 or r+L≥3d+1 in the d∉P_r branch (K18 / true last-layer contact).
3. At least one of the original-coordinate points d,2d belongs to D∪T (K19 / virtual components).
4. For the remaining E pair, the old return window c+s_u+1+A₀≤m (K20), where c=p−d+1 and s_u is the actual period of the designated first point.

Thus, when the phase proof uses “after earlier windows”, it retains d∉P_r, original d,2d∈E, r≥d+η+2, r+L≤3d, and c+s_u+1+A₀>m, as well as the stated numerical/local context. Section 1 of the phase proof derives A₀=3d, L≥d+Δ+2, s_u≥g−c≥d, and e≤2d−2Δ−6. These are part of the branch used to justify the phase costs, not a new general characterization of all DFA placements.

The phase proof shifts the origin to the long root: m=5d−Δ, g=2d−Δ, H={0,3d}, x=2d, u=4d, v=Δ, both u,v∈E. Its initial prefix has cost c+m−d and reaches {3d,u,v}. Do not identify the intermediate virtual set with the actual P_r. The original pair d,2d becomes u,v after this coordinate change.

K21 uses different E cycles, or on a common cycle the reverse phase α=s−β≤g−c−1, or the unobstructed forward phase φ^β(v)≠2d+Δ. In original coordinates that last test is φ^β(2d)≠4d. The common-cycle phase is defined by φ^β(u)=v with 1≤β<s. Section 3 gives the remaining obstruction chain u→v→(2d+Δ), α≥g−c, 2β<s. K22 retains this obstruction chain and the previous branch premises; Section 4 supplies the relay window c+2β≤2d−2Δ−1. “After earlier windows” in K22 includes failure of the K21 alternatives. The source proves automatic satisfaction when d≤3Δ+11 in that branch. Equality of two period lengths alone does not establish a common cycle.

## K28: numerical R2-A after earlier cost/component windows

Read [A components](inputs/frozen/next20/R2_A_COMPONENTS.md), Section 1 (starting context and earlier cost windows), Sections 2–3 (D/T components), and Section 4 (E-cycle windows). This is a direct section reference for the “remaining R2-A” phrase in the PDF, not a reference to an unspecified trial history.

The starting context is short root 0, long root g, G=2d, d<g<2d, m=g+2d, x=m−d, P_r={0,x,t}, t>2g, P₁={p,p−d,p+g}, 2d−g<p<g, p≠d, 2≤r=l<L, e≥2, and η≥0. After the first strict root windows r≥g or p≤r−1 have failed, retain r<g and p≥r. Write Δ=2d−g, θ=m−t, 1≤θ<Δ, c=p−d+1≤d−Δ. The true-last-layer window is r≤η+θ+1. The density window is L>e and r+L≥2d−θ+1; its premise L>e must be retained.

After those windows fail, retain r≥η+θ+2, r+L≤2d−1, r≤d−1; if L>e also retain r+L≤2d−θ. K26 covers the original points d or 2d in D∪T. Thus Section 4's K28 branch additionally requires d,2d∈E. These are precisely the component/cost restrictions hidden by the abbreviation “remaining” in the PDF. They do not assert that a map satisfying all catalogue negations exists.

Section 4 gives the one-cycle return bound c+s+1≤g, the reverse-phase bound c+α+1≤g on a common cycle, and the common-cycle total m+c+s+β+Δ+1≤2m, with φ^β(d)=2d and α=s−β. For the allowed return times H'∈{t_E,2t_E}, the catalogue also retains both φ^{H'}(d)≠3d and the total-cost window m+c+H'+d+Δ+1≤2m. The fixed canonical row K28 states these quantified alternatives. All period/phase quantities belong to the actual permutation on E.

## The five additional predicates and residual definition

The definitions of J_E, J_BAND, J_V, J_RELAY, and T_same are fixed in the [compiled partial theorem](inputs/frozen/next23/PARTIAL_THEOREM.md), Sections 5–6. T_same is named T_22 in that source. The original proofs are [actual E-tail cost](inputs/frozen/next21/E_TAIL_PAIR.md), [half band](inputs/frozen/next21/R2_A_HALF_BAND.md), [phase gate and relay](inputs/frozen/next21/EE_PHASE_GATE.md), and [true-preimage same-cycle condition](inputs/frozen/next22/TRUE_PR.md). They retain B_A=R_old∩{η≥0}; the numerical equations alone do not define B_A.

The residual used in the paper is the version with cutoff m≥14 and the negations of all 46+5 fixed conditions, as in Section 2 of the compiled partial theorem. The later [finite cuts](inputs/frozen/next25/FINITE_CUTS.md) and [cycle budget](inputs/frozen/next25/CYCLE_BUDGET.md) yield the separate necessary bounds m≥16 and numerical m≥29. They do not redefine the residual by replacing it with a scalar relaxation.

## Version and file integrity

`INPUTS.json` gives size and SHA-256 for each canonical source snapshot. `TECHNICAL-SOURCE-MAP.json` states technical supplement version 1.1 (distribution 1.0.0) and includes the canonical catalogue hash, all 46 source correspondences, and the section locators above. `PROVENANCE.json` pins the manuscript and fixed sources supplied with this release packet. Build and record checks are described separately in `VERIFICATION-RECORD.md`.

## December supplement to manuscript 1.1

Section 8 applies the inherited predicates to two subfamilies of Ω. The proof for the middle band uses the [seven-point projection](evidence/seven/PROOF.md). For r=2 and 3≤l≤L the [eight-point mapping](evidence/eight/MAPPING.md) applies for every admissible m. The [first-layer tail](evidence/E_TAIL_P1.md) uses j=1 in both statements. The [verification record](VERIFICATION-RECORD.md) gives the scope of each review and integer check.

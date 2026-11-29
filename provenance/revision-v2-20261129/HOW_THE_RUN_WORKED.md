# How the run worked

Started 29 November 2026 (Europe/Berlin user date). Four agents share the
workspace and review disjoint, contiguous ranges of the supplied book order.
Root builds the terminology register, indexing and build, and reviewed orders
1–99. The later-chapters reviewer completed orders 549–722, then took the untouched
orders 100–188. The other reviewers own189–390 and391–548. These transfers
prevent overlapping source edits. Root also independently rechecked the four-unit
lambda partiality repair, selected arithmetization bounds and guards, the Q countermodel for the missing bounded-quantifier restriction, and coordinated primitive-connective corrections. A late coverage audit identified detached OLP-0717 as lacking a completion record; root then read its complete English and Bengali, revised its terms, and verified all nine pairs of its finite isomorphism example. All source attachments stay
immutable under source/. Required outputs and reviewer-authored scripts and
records are under revision_v2/.

Every completion record is written only after full English/Bengali reading.
The helper enumerates statement environments and runs the user's exact
check_unit.py. It does not infer semantic correctness from checks, hashes, or
historical review labels. Each remaining structural-check difference needs a
specific explanation linked to an authorized correction.

Initial obstacles: grouped term decisions sometimes pair the wrong concepts;
raw English term tokens remain despite the attachment description; historical
findings include false positives and withdrawn corrections; errata identifiers
are not unique and some records cover several files. These are resolved in
OPEN_DECISIONS.md and the per-unit records.

The checkpoint process records completed counts and observed units/hour at
each 45-minute interval. A checkpoint is not a stopping point. Suggested prompt
improvements so far: provide a stable unique erratum ID and a machine-readable
concept-to-rendering map, distinguish tokens from expanded prose, and identify
historical findings separately from still-open claims.


A final cross-chapter check corrected a development mistake in the arithmetization review: OLP-0220 permits both 0 and 1 as empty-sequence codes and fixes emptyseq=0. The later guards, counterexamples, replay scripts and root certificate were reconciled with that governing convention before final compilation. The supersession is explicit in records/audits/sequence_convention_correction.json. This is a reason to check the source’s governing definitions before classifying a local difference as an English error.

Late terminology changes required restarting the staged build. The final source/token freeze is recorded by SHA-256, and the rebuild script now holds an exclusive workspace lock. Each visual receipt identifies the exact compiled PDF hash. Pages are re-inspected after any rendering change.


The first complete page inspection found four renderer issues that the clean TeX log could not reveal: generic captions hid cross-reference numbers; long contents numbers touched their titles; text quote/dash ligatures were disabled in named font families; and active schematic markers printed literally at alignment-cell starts. The repair preserved the frozen units and invoked the existing notation macro explicitly. An independent reviewer checked the renderer and the five intentional source-code quotations. The final page assignments were expanded to cover every affected formula unit, followed by a fresh whole-PDF marker scan and actual image inspection. This shows why a zero-error log must be followed by visual checks.

<!-- RUN METRICS -->

## Measured progress at this merge

Reviewed units: 722/722. Elapsed active wall time: 2.957 hours. Aggregate completed rate across four reviewers: 244.2 units/hour. These are completion counts, not an estimate of proof correctness. Most small driver units take less time than long mathematical proofs.

The main time costs were resolving false historical corrections; coordinated lambda partiality/proof repairs; absent TeX formats/packages and diagram assets; full-build layout. Unit review proceeded concurrently with the build.

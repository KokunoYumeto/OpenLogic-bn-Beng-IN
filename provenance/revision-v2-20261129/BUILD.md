# Complete Bengali edition — final build record

Model: **GPT-6 Astra Pro; effort setting not exposed by this environment.**
Work date: **29 November 2026, Europe/Berlin**.
English authority: supplied commit `2e19d0957dca5effe1e739efb13018573bbc41ce` (24 November 2026).

The complete revised edition contains **722 reviewed units** and **897 PDF pages**. Every unit's SHA-256 in `build/V2_BUILD_STATS.json` matches its delivered revised source. All 722 unit destinations are present in the PDF. The generated driver, final log, `.bbl`, `.blg`, preparation receipt and source-hash receipt accompany the PDF under `build/`.

PDF SHA-256: `6aa2729978ada7e1bfe60acc805582c67fe6af0d2d6dab61a878ce2f1e47b463`.
Generated TeX SHA-256: `0be08086d86bf5760f40d7a1e23f2fbd41d3c4746ce714d643a96924be016229`.

## Final log counts

| Item | Count |
|---|---:|
| TeX errors | 0 |
| Undefined references | 0 |
| Undefined citations | 0 |
| Missing characters | 0 |
| Overfull boxes | 0 |
| Overfull boxes above 2pt | 0 |
| Largest overfull box | 0pt |
| Rerun/changed-label warnings | 0 |

The preparer also reports zero unresolved or substituted missing-reference targets. The final bibliography has no undefined citation. Any nonfatal bibliography metadata or font-style warnings remain visible in the supplied logs; they did not produce missing characters or failed references.

## Engine, packages and fonts

Engine: `XeTeX 3.141592653-2.6-0.999996 (TeX Live 2025/dev/Debian)`; `kpathsea version 6.4.0/dev`.
BibTeX: `BibTeX 0.99d (TeX Live 2025/dev/Debian)`.
Poppler: `pdftoppm version 26.05.0`.
Python: `3.12.14 (main, Aug 25 2026, 14:00:49) [Clang 22.1.3 ]`.

The complete actual LaTeX package inventory, including each package's version/date, is `records/tex_package_versions.txt`, extracted from the final log's `\listfiles` report. Python package versions are pinned in `records/build_requirements.txt`; the machine-readable environment is `records/build_environment.json`.

The attached **Noto Serif Bengali Regular and Bold, version 2.001**, are used without Bengali-font substitution. Latin Modern supplies Latin text; the supplied Open Logic mathematical font choices are retained. The `hfbright.map` driver argument makes the installed CM Bright fonts available to xdvipdfmx. `records/pdf_fonts.txt` lists the fonts actually embedded in the PDF.

- `NotoSerifBengali-Bold.ttf`: SHA-256 `f752131cd292f3e0fd7a25c8fc86f5424062bc06e29f6dfadcb3c09ff4881dd0`.
- `NotoSerifBengali-Regular.ttf`: SHA-256 `04935aea18655c451d05b1d4bb5bdc835226a221663f89a2ecfbcfdc4483e399`.

## Rebuild from the supplied attachments and this overlay

Use a working directory with the original attachments ZIP and this final ZIP. Extract them into the separate directories shown below; the original attachment is deliberately not copied into this deliverable.

```sh
mkdir -p source revision_v2
python3 -m zipfile -e OLP_BN_REVISION_V2_ATTACHMENTS.zip source
python3 -m zipfile -e OLP_BN_REVISION_V2_final.zip revision_v2
python3 -m pip install -r revision_v2/records/build_requirements.txt
python3 revision_v2/records/scripts/restore_review_context.py
python3 revision_v2/records/scripts/rebuild_pdf.py --passes 4
```

Prerequisites are the XeTeX/XeLaTeX and BibTeX executables plus the TeX Live system tree. This run used the Debian TeX Live 2025/dev tree listed above. The script holds an exclusive workspace lock, builds the missing `xelatex.fmt` locally, stages the attachment package, overlays all revised units and changed build files, and places the decided token map next to the staged tools. It obtains only missing packages/assets, checks every recorded download hash, prepares the complete driver, clears disposable reference/bibliography auxiliary files, runs XeLaTeX, runs BibTeX after the first pass, and finishes the remaining XeLaTeX passes. Shell escape is disabled.

The literal engine commands used by the script are below. `TASK_ROOT` means the absolute working directory; it is a placeholder, not a required environment variable.

```sh
TEXMF="{TASK_ROOT/build_env/texmf,/usr/share/texlive/texmf-dist,/usr/share/texmf}" TEXFORMATS="TASK_ROOT/build_env/formats:" xetex -ini -etex -jobname=xelatex -progname=xelatex -output-directory=TASK_ROOT/build_env/formats xelatex.ini
python3 TASK_ROOT/build_work/tools/prepare_full_edition.py
```

From `TASK_ROOT/build_work/build/full-edition`, with the same `TEXMF` and `TEXFORMATS` values:

```sh
xelatex '-output-driver=xdvipdfmx -q -E -f hfbright.map' -no-shell-escape -interaction=nonstopmode -halt-on-error openlogic-bn-Beng-IN-complete.tex
bibtex openlogic-bn-Beng-IN-complete
xelatex '-output-driver=xdvipdfmx -q -E -f hfbright.map' -no-shell-escape -interaction=nonstopmode -halt-on-error openlogic-bn-Beng-IN-complete.tex
xelatex '-output-driver=xdvipdfmx -q -E -f hfbright.map' -no-shell-escape -interaction=nonstopmode -halt-on-error openlogic-bn-Beng-IN-complete.tex
xelatex '-output-driver=xdvipdfmx -q -E -f hfbright.map' -no-shell-escape -interaction=nonstopmode -halt-on-error openlogic-bn-Beng-IN-complete.tex
```

The local format command is needed only when the format does not already exist. The recorded PDF hash identifies this build; a different TeX installation can produce different PDF bytes.

## Missing dependencies and their provenance

The supplied package lacked 35 referenced diagram/photo assets. They were taken from the official OpenLogic archive at the exact English commit. Its URL, bytes and SHA-256 are in `records/build_asset_provenance.json`. Missing TeX dependencies were installed in `build_env/texmf`; their CTAN URLs, bytes and SHA-256 are in `records/package_downloads.json`. The bootstrap script uses these same receipts. External package sources, asset archives, papers and unchanged ancillary attachments are excluded from the final ZIP.

The added Barendregt–Barendsen bibliography entry supports the explicit normal-order dependency in the repaired lambda-calculus argument. Its inspected pages and downloaded-source hash are in `records/lambda_normalization_source.json`. Other inspected mathematical references have separate evidence receipts; the papers themselves are excluded.

## Changed build files and layout decisions

`tools/prepare_full_edition.py` and `tools/edition_metadata.py` are supplied at their attachment-relative paths; the revised bibliography is supplied under `bn-Beng-IN/bib/`. The run's `records/token_translations.json` is an additional build input.

The revised preparer accepts current source hashes instead of frozen release assertions, records the current commit/date/model, expands the common Bengali token map, and fails on a missing cross-reference. It preserves the complete source bodies and the inherited complete-edition integration of detached alternatives. Each of the 722 units has a PDF destination.

Layout repairs use 22mm margins, sufficient header height and paragraph emergency stretch; wider TOC number/page boxes; adequate signed-formula label width; the Bengali assumption caption; table widths that include column padding; local modal-table spacing; and an additional display line break in the long QR bound. The `maxwidth` environment from current upstream is supported by a build compatibility definition, with `adjustbox` loaded before active Open Logic notation. A bar over a bold theory name is drawn outside the text alphabet so Q and barred-Q remain visibly distinct. Mathematical `\small` declarations are moved outside display math only for font selection. No overfull box was removed by shortening a unit's text.

An explicit Bengali একটি before an article-bearing source token is expanded only once. This is a narrow, counted rendering adjustment, recorded by unit in `PREPARATION.json`; the original token machinery remains in the source files. All other reader-level transformations and their affected units are likewise recorded there.

The first visual inspection exposed generic tag-reference captions, tight TOC section-number spacing, literal TeX quote/dash sequences, and 67 formula markers incorrectly printed at alignment-cell starts. The final preparer supplies numbered references, a 3.3em section-number box and TeX text ligatures on both named font families. Inside alignment environments it expands schematic markers through the existing configurable `\formula` macro, protecting prose/code arguments; it never hardcodes the Greek glyphs or edits a source formula. All affected units are included in the final visual regression assignments. The original findings and the repair decisions are preserved in `records/audits/visual_build_corrections.json` and the development inspection receipts.

Two paired-backtick ASCII code snippets in OLP-0660 are rendered as literal monospaced text, preserving `B!` and `!B` without triggering TeX's inverted-exclamation ligature. Ordinary single/double TeX quotation marks retain normal text ligatures. The final whole-PDF scan finds only the five intentional source-code mentions, with no unexplained mathematical marker.

## Pages visually inspected

The pages below are **physical PDF page numbers, starting at 1**, not the printed page labels. Reviewers opened the rendered images after the final source/build hashes were fixed. The full front matter, every chapter opening (79 level-two entries including the bibliography), selected proof trees and tables, corrected arithmetic/lambda/modal displays, and every bibliography page were inspected. The source selection and exact PDF hash are in `records/visual_qa_manifest.json`; observations are in the four `visual_qa_*.json` files.

### GPT-6 Astra Pro; effort setting not exposed; review_later_chapters

Pages: 25, 34, 43, 52, 72, 85, 95, 107, 113, 114, 115, 133, 134, 154, 155, 157, 158, 177, 178, 179, 189, 190, 194, 207, 208, 210, 218, 232, 246, 255, 261, 262, 263, 268, 278, 279, 280, 281, 282, 283, 284, 285, 286, 287, 290, 305, 317, 325, 340, 366, 376, 387, 388, 390, 391.

- Pages 25/34: chapter 1/2 headings and Bengali prose are clear. Quotation marks around the empty-set notation and Bengali phrases now appear as proper text quotes. Displayed set equations and the ordered-pair matrix fit without clipping.
- Pages 43/52: function definitions, range notation and the source-correction note are legible; dashes/quotes in the examples now render typographically. Chapter4 note boxes retain clear borders and padding, with no overflow.
- Pages 72/85: the long number-construction title fits; the equivalence-relation proof and end mark are separated. The Hilbert hotel arrow diagram, circled first room, labels and citation are clear and within the text area.
- Pages 95/107: chapter 7/8 introductory boxes and dense prose are unclipped. Valuation/connective symbols and the two bottom criterion lines are legible. Bengali text quotes have no literal paired-backtick artifacts.
- Pages 113/114: LK opening, sequent definitions and all displayed rule panels are intact. Premises, bars, conclusion lines and left/right rule labels remain separated, including the universal rule panel at the bottom of114.
- Pages 115/133: existential-rule panel, eigenconstant discussion and side-by-side counterexample proof trees fit. The footnote on115 is clear. Natural-deduction introduction, source note and quoted discharge notation on133 are readable.
- Pages 134/154: the natural-deduction panels preserve discharge superscripts, vertical dots and disjunction-elimination branches. The tableau introduction box, signed-formula display and closure prose show no overlap or missing glyphs.
- Pages 155/157: signed-connective and Cut panels have aligned bars/branches. Tableau definition and three worked line-numbered arrays keep distinct formula and justification columns, with clear closing marks.
- Pages 158/177: tableau checkmarks and truth-sign columns are clear. Axiomatic-deduction title, introduction box and finite auxiliary-constant explanation fit; the final definition does not collide with the footer.
- Pages 178/179: the prose/rule examples on178 are readable despite intentionally generous vertical spacing. On179 the fourteen propositional axioms and two quantifier axioms show normal configured Greek variables at every alignment-cell start; no raw !A remains. Equation numbers align and do not collide with formulas.
- Pages 189/190: numbered identity axioms, source notes and proof endings are intact. The legacy Ax0–Ax3 paragraph, nine-part proposition and two derivation tables remain legible and inside the margins.
- Pages 194/207: completeness opening and indented quotation are well spaced. Lowenheim–Skolem statements, closed-term-carrier notation and Skolem discussion fit; ordinary references show result numbers.
- Pages 208/210: the previous generic-caption defect is visibly resolved. The maximal-consistency proof now names distinct propositions, including9.18/10.18/12.26/11.18 and9.21/10.21/12.29/11.21. References in the disjunction cases also retain their item numbers. The chapter 14 opening, bullets, source note and footnote are unclipped.
- Pages 218/232: long syntax/semantics titles fit. Logical-symbol enumeration and structure-language notation are readable, with orderly indentation and no missing Bengali or mathematical glyphs.
- Pages 246/255: theory/model definitions and numbered qualifications fit. The beyond-first-order opening box, italic Latin title and many-sorted subsection heading remain clear; ordinary text quotes and dashes render cleanly.
- Pages 261/262: the irrational-power example retains legible nested radicals/exponents and aligned equalities. The BHK prose, three classical schemas and six negative-translation clauses fit. In particular the first translation clause starts with the proper Greek formula variable and superscript N, without a raw marker.
- Pages 263/268: intuitionistic Kripke clauses and the transition to modal logic are legible. The cut-elimination opening has intact source notes and two aligned proof trees, with separate Cut labels and no border collision.
- Pages 278/279: interpolation introduction, theorem/lemma statements and the long section heading fit. Negation-case proof trees and paired interpolant sequents display Greek variables at their starts, with readable connective labels and adequate column separation.
- Pages 280/281: implication cases retain clear proof bars, four-way sequent arrays and numbered side conditions. Language-inclusion alignments and their Bengali connecting words are legible; no raw formula markers, clipping or overlap appears.
- Pages 282/283: universal/existential proof cases show complete quantifier glyphs, fresh-constant notation and aligned multi-step trees. The Sheffer-rule exercise and Beth definability displays are visible with resolved numbered proof references.
- Pages 284/285: Beth/interpolation sequents show proper configured Greek formulas at the left edges. Prime marks, relation arguments and source notes are intact. The subsequent cut-elimination introduction and displayed Cut rule fit.
- Pages 286/287: all large Cut transformation trees fit with readable braces, premise labels and conclusion bars. In BN-SRC-531 on286, the literal monospaced snippets visibly read B! and !B, with no inverted exclamation. The Herbrand statement and multi-step proof trees on287 are unclipped.
- Pages 290/305: natural-deduction grafting and normalization examples have clear discharge labels, dots, proof bars and conclusion symbols. Source-correction notes and lower-page prose remain readable.
- Pages 317/325: proof-search model clauses and the wrapped function equation fit. The propositions-as-types opening note, lambda terms and typed formulas render cleanly with normal text quotes/dashes.
- Pages 340/366: sequent-rule comparison, three-step derivation and general derivable-rule display are intact. Reduct/expansion definitions, indexed model symbols and section transition fit without clipped text.
- Pages 376/387: arithmetic-model displays align; source notes and the barred theory symbol remain distinct. The interpolation chapter opening and separating-model diagram have legible Gamma/Delta/chi labels and a clear caption.
- Pages 388/390: sentence-separation entailments, quantified displays and the fresh-constant proof are legible. The amalgamated-model clauses and the next definability section retain readable indices, primes and notes, with no alignment-marker artifacts.
- Page 391: the full Beth definability proof is readable. Paired universal statements, compactness/interpolant entailments and the final equivalence all display their configured formula symbols, primes and argument lists correctly; the proof end mark is inside the text area.

### review_proof_computability — GPT-6 Astra Pro; effort setting not exposed

Pages: 312, 313, 326, 327, 387, 392, 399, 420, 442, 458, 478, 487, 492, 493, 496, 497, 498, 500, 501, 502, 504, 512, 513, 518, 519, 521, 522, 523, 525, 528, 529, 531, 532, 533, 537, 538, 539, 540, 541, 542, 546, 553, 557, 564, 575, 591, 598, 612, 617, 627, 631, 632, 640, 653, 662, 677.

- {"pages": [312, 313, 326, 327], "finding": "The classical translation theorem, nested proof clauses, natural-deduction proof trees, Curry–Howard correspondence table, reduction display and rank formulas are legible and remain within the page and text boundaries."}
- {"pages": [387, 392, 399, 420, 442, 458], "finding": "Chapter openings, interpolation diagram, editorial boxes and the Turing-machine and undecidability introductions have intact Bengali shaping, clear mathematical symbols and no visible clipping or overlap."}
- {"pages": [478, 487, 501, 502, 531], "finding": "Previously defective TeX quotation pairs now render as opening and closing quotation marks. The checked Bengali and Latin quotations no longer show doubled raw backticks."}
- {"pages": [492, 493, 496, 497, 498, 500, 501, 502], "finding": "LK and natural-deduction code tables, example proof trees, Sequent/InitSeq, NDNode/NDLocal, zero-discharge and vacuous-introduction cases, OpenAssum, FreshConstBound and QR displays fit within the text width. Long expressions and their Bengali explanations remain distinct and readable."}
- {"pages": [504, 512, 513, 518, 519, 521, 522, 523], "finding": "The Q axiom list and representability proofs display numerals, bars, equality chains, quantifiers and formula letters correctly. Added alignment-regression pages show the intended mathematical symbols; Bengali justifications beside equalities fit without collisions."}
- {"pages": [525, 528, 529, 531, 532, 533], "finding": "The theory and incompleteness chapter openings, computable-inseparability implication chains and diagonal-lemma displays are clear. Numbered equations 37.1 and 37.2 and their nearby references are legible; nested corner notation remains intact."}
- {"pages": [537, 538, 539, 540, 541, 542], "finding": "Derivability conditions, the second-incompleteness proof and the Löb proof render with gamma/theta/phi symbols rather than leading active-math shorthand. Equation numbers 37.5–37.25 and Bengali annotations are readable and separated from the formulas. The informal seven-step argument and subsequent proof continuation have no clipping."}
- {"pages": [546, 553, 557, 564, 575, 591, 598, 612, 617, 627], "finding": "The second-order, lambda-calculus and many-valued chapter openings have clean headings, visible logical and lambda symbols, readable editorial boxes and footnotes, and no missing Bengali glyphs or page-edge overflow."}
- {"pages": [631, 632], "finding": "The formerly defective first sequent display on physical page 631 now begins with phi_1 (φ₁), with no literal !A_1. Both boxed pairs of inference rules, the n-sided sequent displays and the following definitions and theorem remain inside their boundaries."}
- {"pages": [640, 653, 662, 677], "finding": "The modal chapter openings show clear square/diamond and consequence symbols, legible inference rules, intact Bengali shaping and unobstructed page numbers. No visible overlap or clipping was found."}

### /root/review_lambda_modal; GPT-6 Astra Pro; effort setting not exposed

Pages: 569, 570, 571, 573, 574, 653, 654, 655, 663, 664, 683, 684, 685, 686, 696, 697, 705, 706, 710, 711, 712, 716, 721, 731, 737, 738, 739, 744, 751, 757, 758, 759, 760, 762, 770, 776, 784, 794, 801, 811, 818, 824, 833, 847, 861, 870, 879, 888, 889, 890.

- The final lambda representability proof, T/U witness selector and total-composition/recursion formulas fit cleanly. The Barendregt–Barendsen citation is legible, curly quotation marks now render correctly, and all overbars, primes and subsection headings are unclipped.
- The selector lemma, primitive-recursion notes and minimization case distinction are aligned and legible. Curry/Turing fixed-point equations and the explicit Turing-Y wording fit naturally; long running headers and source-correction notes remain inside the margins.
- The minimization proof continuation and normal-order citation are clear; the white space on574 follows the proof's end. The frame-definability chapter opening has correctly shaped Bengali headings, distinct modal/Fraktur glyphs and unclipped inline countermodel formulas.
- Both modal correspondence tables stay inside their borders; long first-order conditions wrap cleanly within cells. The two-world diagram has separated labels/arrows, and table captions, exercise references and the source note are readable without collisions.
- The normal-logic definition and rk-rule proof retain clean list/display alignment. The formerly raw leading !A_1 in the aligned induction now renders as φ_1 throughout, with subscripts and nested modal implications intact; no new overflow appears.
- Canonical-model completeness pages are legible despite dense superscript/subscript notation. The correspondence table, italic source notes and numbered proof cases stay within their bounds; repeated R-superscript-Sigma terms and Box-inverse sets are visually distinct.
- All five formerly raw leading formula markers in the long frame-completeness calculation now render as φ with proper subscripts. The intervening justifications, numbered references and QED marker align cleanly. The filtration opening and finite-model cardinality notation remain legible.
- The modal-tableau opening, prefixed-formula displays and editorial box are clean. The propositional rule table has intact cell borders and inference bars; the primitive-falsity closure box fits and all T/F signs and prefix symbols remain separated.
- The S5 rule table, six-line closed-tableau example and closure marker are aligned with clear rule references. The K-completeness page preserves the numbered branch conditions, fair-scheduling correction and model displays without clipping or footer collision.
- The sequent-calculus chapter's introductory box, modal rules and Indrzejczak hyperlink are readable. Both paired counterexample trees, the long K derivations and bottom duality proof fit the text area with separated inference bars and labels.
- The T/D/B/4/5 modal-rule table, exercises and K4 derivation are clean and unclipped. The temporal-logic opening has intact Bengali headings and the repaired quotation marks render as curved quotes, with ordinary paragraph wrapping preserved.
- Epistemic-logic boxed credits, numbered examples and mixed-language book citation fit naturally. On731 the previously reported quotation marks now render correctly; nested radicals/exponents, logarithms and the proof-completion paragraph are clear and unclipped.
- The wide natural-deduction tree and exercise list on737 are correctly aligned. The axiom displays on738 now show φ at every formerly raw !A start, including58.3–58.5 and58.7; equation numbers, nested parentheses and QED boxes remain clear.
- On739 the formerly literal TeX quotation marks are now proper curved quotes, with world-relation notation and Bengali text unaffected. The soundness/completeness chapter's two boxes and added proof paragraphs are unclipped and have adequate separation.
- The intuitionistic-tableau opening has clean signs, prefixes and centered displays. Physical757's formerly defective equations62.2,62.4,62.7 and62.8 now show φ/ψ correctly; the equation numbers and repaired quotes remain aligned without overflow.
- The remaining material-conditional equations62.9–62.13 and strict-conditional equations62.14–62.25 now render all leading φ/ψ markers correctly. Equation-number spacing is clear, including an extra magnified check of62.9; strict-implication glyphs, footnote and exercise list are unclipped.
- Equation62.28's leading formula marker is now φ, matching the surrounding strict-conditional equations. Exercise lists and quoted English/Bengali phrases are clean. The minimal-change chapter's sphere diagram, shaded intersection, labels and modal notation remain legible.
- Set-theory chapter headings, extensionality and Russell displays, and the separation-schema box are intact. Curved quotes are now correct; the long bottom footnote is clearly separated from the box and footer, with Latin principle names and citations legible.
- Ordinal-order examples and the transfinite-recursion page have clean Bengali shaping and distinct ω/α notation. The V-alpha definition, union bound and Bengali side conditions align correctly, and both footnotes remain legible above the footer.
- Replacement and ordinal-arithmetic chapter openings have clean headings and paragraph breaks. Relativized quantifiers, Z/ZF notation, source-correction prose and the two-line reverse-lexicographic definition fit without collision or loss of superscripts.
- The cardinality pages preserve distinct Fraktur letters and clear exponent/cardinality bars. Rank notation, disjoint-union/product formulas, the long correction note and bottom exercises fit within the text area with intact Bengali shaping.
- The Tarski–Scott discussion and definition have clear set-builder notation and a separated footnote; the long correction paragraph is unclipped. The proof-writing chapter preserves italic emphasis and curved quotes around mathematical examples, with clean section spacing.
- Induction's numbered base/successor steps, inline formulas and bold headings are readable. The biographies' Bengali names/dates and mixed Latin citations fit cleanly; repaired quote ligatures have not damaged nearby Bengali shaping.
- The historical calculus plot retains its black curve, colored secants, readable axes and labels; the surrounding slope fraction and Bengali explanation are unclipped. The Greek alphabet table has distinct names and lowercase/uppercase columns, with intentional white space below.
- The Fraktur alphabet table is evenly aligned with distinct letterforms. Bibliography entries, accents, italic titles and URLs wrap cleanly; the Barendregt–Barendsen entry visibly includes the revised-edition dates, theorem4.22 and p30 without clipping.

### GPT-6 Astra Pro; root; effort setting not exposed

Pages: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 890, 891, 892, 893, 894, 895, 896, 897.

- Opened and inspected all 15 regenerated two-page sheets for the delivered PDF hash: physical pages 1–22 and 890–897.
- The title page has clear Bengali shaping, edition/date/model information and intact margins; physical page 2 is the intentional reverse of the title page.
- Every contents page is legible, with aligned page numbers and sufficient space after two-digit section numbers such as 10.10, 30.10 and 75.10. No heading, leader or numeral clips or overlaps.
- The introduction and its editorial frame fit the page; Bengali conjuncts, punctuation and link text render correctly.
- Every bibliography page was inspected. Accented author names, italics, hanging indents, URLs and page ranges are intact. The final bibliography shows curved quotation marks and en/em dashes rather than literal TeX sequences, including the Turing title and the I–IV range.
- No unresolved clipping, missing visible glyph or text overlap was found on the assigned pages.


## Verification commands

```sh
python3 revision_v2/records/scripts/merge_records.py --final
python3 revision_v2/records/scripts/verify_rendered_formula_markers.py
python3 revision_v2/records/scripts/final_quality_gate.py
```

The final gate checks complete unit/errata/historical-finding/candidate/event coverage, each checker category's explanation, current unit hashes, exact build inputs, clean log counts, all PDF unit destinations, font presence and observed visual coverage. Rendering alone does not mark a page as inspected. Mathematical event records distinguish translation comparisons, limited computations, independent subargument checks and cited background; the build check itself is not a proof of the mathematics.

These visual receipts certify the delivered PDF hash. If a later rebuild produces different PDF bytes, its pages must be inspected and its visual receipts refreshed before running the complete final gate; the compilation gate in `rebuild_pdf.py` remains independently usable.

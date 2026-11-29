# Open decisions resolved during the run

## OD-001 — Work division and provenance

The initial assignment divided the supplied book order into disjoint ranges: root
1–188; proof/computability 189–390; lambda/modal 391–548; later chapters
549–722. OD-011 records the later handoff of untouched orders 100–188. Chapters were reviewed in order within each assigned range, with coverage-audit gaps completed explicitly. The model identity
provided by this environment is GPT-6 Astra Pro. The exact effort setting is
not exposed and is reported as unavailable, never guessed. Root merges the
records and checks common terminology and the complete build.

## OD-002 — Required units that need no textual alteration

The prompt requires all reviewed units and also excludes unchanged source
copies. Its explicit exception says that requested deliverables always go in.
A unit whose full review establishes that no correction is needed is therefore
included as a required reviewed deliverable with zero changes, not altered
cosmetically to manufacture a revision. Unchanged ancillary source files and
English reference copies are excluded from checkpoint and final archives.

## OD-003 — Configurable term tokens remain in the attachment

Contrary to the prompt's description, the actual Bengali contains many
`!!{...}` tokens. Preserve their source machinery and give them one shared
Bengali expansion in the build. Count raw tokens separately from literal
Bengali renderings in TERMS.tsv. Review their grammatical context sentence by
sentence. This follows the task's preservation rule and its terminology goal.

## OD-004 — Errata IDs and reference application

The French list has repeated unit IDs and records covering several files.
Assign EFR-001 through EFR-361 in list order; each file covered by one entry
receives its own application row with the shared EFR ID. This produces 228
file-associated class-b rows for 226 source entries; the additional comma
record is OTHER-OLVIS-0133-COMMA. The patch has been applied to a scratch-only
English reference by exact unique hunk matching (152 files); that reference is
never delivered as an unchanged source copy.

## OD-005 — Historical findings and current authority

Read unit-associated records from KNOWHOW/findings and the evidence files that
KNOWHOW/README identifies as their nonduplicated locations. Keep substantive
corrections still justified by current mathematics. Withdraw false historical
claims with reasons; obsolete notes may be updated or removed when an
upstream change makes them false, with an explicit upstream/decision record.
Historical proof computations are background evidence, not computations
claimed as newly run here.


## OD-006 — Bengali prose inside mathematical displays

Bengali words inside \text or \intertext are translatable prose. Standardizing these words preserves mathematical operators, variables, quantifiers and scope. The structural checker treats an entire display as a string, so such a change can produce a math difference; each is explained at its unit.

## OD-007 — Missing diagram assets and TeX dependencies

The supplied source tree includes diagram references but omits the diagram files. Fetch the exact English commit's assets from the official OpenLogic repository for the build, and record the archive URL and SHA-256. Do not include these unchanged external sources in the deliverable ZIP. A reproducible setup script obtains them. Missing TeX packages are installed into a private build tree from CTAN; their URLs and hashes are recorded, with no package sources included in the archive.

## OD-008 — Newly discovered errors and protected machinery

Case: The complete comparison can discover a source error absent from both the supplied errata and historical findings; correcting it can require formulas, rules, citations or scope qualifications.

Options: Preserve a demonstrated defect because it was not previously listed, or repair the mathematics with a separately traceable new erratum.

Decision: Repair the demonstrated defect, preserve every unaffected paragraph and statement, and identify the change in ENGLISH_ERRATA_NEW.tsv, CHANGES.tsv and CHECK_EVENTS.tsv. Add only the machinery necessary for that repair.

Reason: The opening instruction explicitly resolves unprovided cases by the goal of a mathematically correct revised edition. A new proof citation or rule is recorded as a repair, never silently represented as unchanged English.

## OD-009 — Primitive connectives and proof-system scope

Case: The general language/default tags permit primitive truth constants and biconditional, while several introductory calculi omit their rules or closure cases.

Options: Restrict the language silently, rewrite all proof-theory inductions with new rules, or make the introductory systems support the language and state a narrower basis where the later development requires it.

Decision: Add guarded primitive cases to introductory LK, natural deduction, ordinary/modal tableaux and the axiomatic system, with matching soundness/completeness details. State explicit truth/biconditional abbreviation conventions in the later proof-theory development whose existing cut/normalization arguments use that basis.

Reason: This preserves the general language and source theorem intent, while stating precisely the actual rule basis of each metatheory. The new local biconditional rules have a separately recorded exhaustive Boolean certificate.

## OD-010 — Background normalization theorem and bibliography

Case: Correcting strict partial-function representation requires the theorem that normal-order reduction reaches a normal form whenever one exists.

Options: Assert the no-normal-form conclusion without support, insert a long new general normalization proof, or cite a precise inspected primary statement.

Decision: Cite Barendregt and Barendsen, Introduction to Lambda Calculus, revised2000, Theorem4.22, p.30, and add its bibliography entry. Record the URL, SHA-256 and pages inspected. Keep the general theorem as explicitly cited background and independently check only its application to the repaired search.

Reason: This makes the proof dependency explicit without claiming a new proof of the entire standardization theorem or shipping an external source copy.

## OD-011 — Review-range transfer

Case: The later-chapters reviewer finished orders 549–722 while root was still balancing introductory review, cross-unit proof repairs, and the build.

Options: Leave the completed reviewer idle, or transfer a contiguous untouched range with explicit ownership.

Decision: Root completed orders 1–99; the later-chapters reviewer then took untouched orders 100–188. The other two original ranges remain unchanged.

Reason: This preserves chapter order, avoids overlapping edits, and permits root to handle cross-unit mathematics and build verification without delaying full coverage.

## OD-012 — Contextual article expansion

Case: Some otherwise correct Bengali sentences already say একটি before an `!!a{...}` token; the inherited build expands the token with another একটি.

Options: Rewrite protected token machinery in many units, leave duplicate Bengali articles, or make the rendering context-sensitive.

Decision: Before token expansion, suppress only the token's a modifier when the immediately preceding explicit Bengali text is একটি plus whitespace. Preserve the explicit word and every source unit. Record each affected unit/count in the preparation receipt.

Reason: This repairs a rendering grammar defect without altering mathematics or source tokens. It is unrelated to overfull-box removal; the preceding interim build already had zero overfull boxes.


## OD-013 — Empty-sequence aliases govern later proof coding

Case: A development repair treated only the prime-product value 1 as the empty-sequence code, while OLP-0220 explicitly permits 0 and 1 and chooses emptyseq=0.

Options: Change the earlier convention throughout, or preserve it and correct the later guard and review records.

Decision: Preserve OLP-0220. Seq accepts 0 or exact prime-product reconstruction; empty contexts have length zero under the relevant guard. Use genuine gap-factor codes for malformed-input counterexamples. Withdraw the incompatible development claims and synchronize their notes, events, finite certificate and replay scripts. Define sequenceBound(x,0)=1 explicitly, avoiding an undefined negative prime index.

Reason: A cross-chapter correction must respect the actual governing definitions. No English defect is claimed merely because it differs from a convention the reviewer initially assumed.

## OD-014 — Frozen inputs and serial compilation

Case: Late terminology edits can arrive after staging, and two build processes can otherwise overwrite the same aggregate TeX and auxiliary files.

Options: Accept a stale or mixed build, or freeze source/token hashes and serialize staging plus compilation.

Decision: Use the final 722-unit and token hash receipt, hold a nonblocking exclusive workspace build lock, and verify all compiled inputs against the delivered files. Any later source change requires a fresh build before visual certification.

Reason: The complete PDF must be demonstrably built from the same revised units that the final archive contains.


## OD-015 — Visual findings resolved in the renderer

Case: Inspection of the first fully compiled PDF found repeated generic cross-reference captions, cramped two-digit TOC section numbers, literal TeX quote/dash sequences, and 67 unexpanded schematic formula markers at alignment-cell starts across 18 units.

Options: Edit otherwise correct source formulas and quotations, retain the defective rendering, or repair the renderer while preserving the frozen source files.

Decision: Convert both inherited generic hyperlink captions to numbered references; widen the section-number box to 3.3em; enable TeX text ligatures on the named Latin/Bengali fonts; expand recognized schematic markers inside mathematical alignment environments through the existing configurable formula macro, with prose/code arguments protected. Rebuild, inspect the new PDF, and include all affected formula units in regression page assignments.

Reason: These are observed rendering defects, not mathematical source changes. The explicit formula call preserves the configured notation and five intentional prose quotations of source tokens. The initial PDF and its inspections are superseded by the final build; receipts identify the exact hashes. A follow-up PDF-text check also protects paired-backtick ASCII source-code snippets from TeX punctuation ligatures: literal B! must not become B¡. Only the two quoted snippets in OLP-0660 match this narrow code-rendering rule.


<!-- PER-UNIT DECISIONS -->

# Unit-specific decisions

## OLP-0005-D1

Case: English explicitly defines both elements and members as names of set constituents.

Options: Delete source synonym; preserve it as a quoted definitional gloss.

Decision: Keep সদস্য only as the source-defined initial synonym; use উপাদান consistently for the technical concept thereafter.

Reason: One chosen term in exposition must not erase an explicit source statement about synonymous names.

## OLP-0016-D1

Case: Source explicitly gives two names for one order concept

Options: Two running Bengali terms; duplicate identical Bengali labels; one Bengali term with source synonym gloss

Decision: Use রৈখিক ক্রম throughout, retaining total/linear names only in the introductory parenthetical technical gloss.

Reason: Preserves source information while giving the concept one running Bengali rendering, as with explicit member/element aliases.

## OLP-0021-D1

Case: EFR-294 class c: disjoint cases convention

Options: Weaken to overlapping agreeing cases, or retain source sufficient convention.

Decision: Retain the source convention.

Reason: The paragraph presents a sufficient unambiguous recipe, not a characterization of every valid piecewise definition.

## OLP-0030-D1

Case: FA0030-PROOF-COMPLETENESS and FA0030-ZERO-POWER

Options: Add independent explanatory paragraphs or retain adequate source argument.

Decision: Retain source-faithful full construction.

Reason: The diagonal array construction establishes enumeration; the empty-tuple convention supplies n=0. No mathematical defect justifies adding exercise solutions.

## OLP-0040-D1

Case: EFR-331 class c: commented h example and shared label

Options: Alter comment/label or retain intended source machinery.

Decision: Retain both unchanged.

Reason: Finite-word example is inactive; repeated reference is shared intentionally across alternatives, and reader namespaces preserve both units.

## OLP-0048-D1

Case: Completeness theorem names classes; proof quantifies over sequence representatives.

Options: Change every later h to a class; or retain representatives and state the comparison convention.

Decision: Retain representatives and explain that all bounds/orders apply to their classes.

Reason: Preserves all formulas and the intended valid proof; no independent false theorem follows from the shorthand.

## OLP-0051-D1

Case: Informal successor-closure reformulation3′ omits seed0.

Options: Read seed implicitly from clause1; or spell out the same inherited seed.

Decision: Spell out containing0, without a separate new mathematical-error claim.

Reason: The preceding characterization already supplies0 and the immediately following formal closure construction uses that seed. This avoids the otherwise empty least closed set.

## OLP-0079-D1

Case: BN-SRC-028 abbreviated right-conjunction proof

Options: Treat as invalid proof; or honor the preceding tacit-structural-rule convention.

Decision: Reject the strong invalid-proof claim; retain explicit Bengali weakening/exchange steps as useful expansion.

Reason: OLP-0077 explicitly says contractions, exchanges and weakenings are tacitly included when necessary. The expanded tree is correct and improves readability without changing the theorem.

## OLP-0092-D1

Case: BN-SRC-038 repeated RightLabel before DischargeRule

Options: Diagnose duplicate rendered label; or retain harmless cleanup with accurate macro explanation.

Decision: Retain received removal as cleanup, reject any implication of duplicate output or false inference.

Reason: open-logic-config.sty243 defines DischargeRule as RightLabel plus LeftLabel; bussproofs.sty1044 overwrites the same label box with global setbox.

## OLP-0113-D1

Case: Reviewer qualification or evidence boundary

Options: Not a new unresolved choice.

Decision: Freshness is local to the quantifier-rule subderivation; renaming is not a global replacement of constants that might appear in the final conclusion. Repeated subderivations may be copied before renaming.

Reason: Retained verbatim from the complete unit review; see that record for context and evidence.

## OLP-0118-D1

Case: Reviewer qualification or evidence boundary

Options: Not a new unresolved choice.

Decision: The theorem is retained under the explicitly repaired auxiliary-parameter convention. The defective claim is that an arbitrary original derivation can be reused literally, not that weakening is false in the intended standard calculus.

Reason: Retained verbatim from the complete unit review; see that record for context and evidence.

## OLP-0128-D1

Case: Informal term-domain scope

Options: Leave all terms or make ground-term restriction explicit

Decision: Use closed terms

Reason: The formal term-model definition and final outline paragraph both require closed terms; variables are not elements supplied by the Henkin witness construction.

## OLP-0136-D1

Case: Identity in direct compactness

Options: Restrict theorem to equality-free language or supply missing quotient step

Decision: Retain general theorem and add quotient construction

Reason: The earlier identity unit supplies the intended model; finite satisfiability alone establishes equivalence and congruence because each required law involves finitely many sentences.

## OLP-0151-D1

Case: Truth-functionally complete terminology

Options: Retain inconsistent ফলন stem or derive from settled truth-functional

Decision: সত্যমান-অপেক্ষকধর্মীভাবে পূর্ণ

Reason: Derived, not externally attested in this run, from settled সত্যমান-অপেক্ষকধর্মী and পূর্ণ. Sent to the global terminology auditor for consistent reconciliation.

## OLP-0160-D1

Case: Informal function-arity summary

Options: Classify as a false unary restriction or read with the following formal definition

Decision: Contextual clarification, not a false formal statement

Reason: The formal definition0161 is explicit about arity; existing Bengali makes it explicit at introduction without altering the intended claim. The duplicate0645 disposition is reconciled to the same reading.

## OLP-0164-D1

Case: EFR090 exercise assumptions

Options: Call every omitted routine convention a false theorem or state relevant scope explicitly

Decision: Retain exercises with explicit unary arity; use established fresh-symbol and free-for conventions

Reason: These are the classc implicit assumptions identified by the supplied errata; no new false theorem is asserted.

## OLP-0169-D1

Case: EFR082 informal domain claim

Options: Treat an unsatisfiable sentence as a counterexample to a formal theorem or clarify the intended models case

Decision: Insert পরিতৃপ্তিযোগ্য in the introductory sentence

Reason: The supplied erratum classifies this as general exposition; the clarification excludes the vacuous unsatisfiable case without changing any formal statement.

## OLP-0072-D1

Case: Fresh constants in restricted application languages

Options: Require the original language to contain an unused constant or allow a finite conservative proof-language extension

Decision: Allow finite auxiliary constants internally; endsequent stays in the original language

Reason: This matches the explicitly repaired axiomatic convention0113, supplies witnesses for constant-free languages, and preserves soundness by arbitrary model expansion. It is a proof-language scope clarification, not a new inference rule.

## OLP-0643-D1

Case: Legacy Ax0–Ax3 scope and BN500

Options: Import the modern closed-term axioms or state the older all-formula system evidenced by the proofs

Decision: State the legacy system and its capture-free general-term convention explicitly

Reason: The generalization proof needs universal closures of axioms; weak generalization replaces constants by variables. Modern q1/q2 would invalidate those proof steps. This is a local context declaration, not a change to the modern calculus.

## OLP-0643-D2

Case: Existential quantifier in the legacy four-axiom fragment

Options: Leave the final existential result without governing axioms or state the negated-universal abbreviation

Decision: Use the standard abbreviation in this legacy section

Reason: The Ax0–Ax3 proofs govern universal quantification and classical tautologies; the existence consequence then follows by contraposition and Ax1.

## OLP-0685-D1

Case: Proof-theory connective basis under standalone primitive tags

Options: add new primitive rules and redo all structural proofs / specify the basis used by the displayed systems

Decision: Treat top and iff as explicit abbreviations throughout this proof-theory development

Reason: The displayed rules and induction cases cover falsity, negation, conjunction, disjunction, implication and quantifiers; the definitional expansion preserves classical, intuitionistic and minimal meanings. The convention is stated in the part driver and every relevant standalone chapter introduction.

## OLP-0700-D1

Case: Proof-theory connective basis under standalone primitive tags

Options: add new primitive rules and redo all structural proofs / specify the basis used by the displayed systems

Decision: Treat top and iff as explicit abbreviations throughout this proof-theory development

Reason: The displayed rules and induction cases cover falsity, negation, conjunction, disjunction, implication and quantifiers; the definitional expansion preserves classical, intuitionistic and minimal meanings. The convention is stated in the part driver and every relevant standalone chapter introduction.

## OLP-0659-D1

Case: Proof-theory connective basis under standalone primitive tags

Options: add new primitive rules and redo all structural proofs / specify the basis used by the displayed systems

Decision: Treat top and iff as explicit abbreviations throughout this proof-theory development

Reason: The displayed rules and induction cases cover falsity, negation, conjunction, disjunction, implication and quantifiers; the definitional expansion preserves classical, intuitionistic and minimal meanings. The convention is stated in the part driver and every relevant standalone chapter introduction.

## OLP-0663-D1

Case: Proof-theory connective basis under standalone primitive tags

Options: add new primitive rules and redo all structural proofs / specify the basis used by the displayed systems

Decision: Treat top and iff as explicit abbreviations throughout this proof-theory development

Reason: The displayed rules and induction cases cover falsity, negation, conjunction, disjunction, implication and quantifiers; the definitional expansion preserves classical, intuitionistic and minimal meanings. The convention is stated in the part driver and every relevant standalone chapter introduction.

## OLP-0672-D1

Case: Proof-theory connective basis under standalone primitive tags

Options: add new primitive rules and redo all structural proofs / specify the basis used by the displayed systems

Decision: Treat top and iff as explicit abbreviations throughout this proof-theory development

Reason: The displayed rules and induction cases cover falsity, negation, conjunction, disjunction, implication and quantifiers; the definitional expansion preserves classical, intuitionistic and minimal meanings. The convention is stated in the part driver and every relevant standalone chapter introduction.

## OLP-0678-D1

Case: Classical case in the normal-N2 to cut-free-G2 proposition

Options: restrict the proposition to intuitionistic calculi / supply the classical sequent-calculus route

Decision: Classical proof-gap repaired using prop:N2-to-G2 plus sequent translations/cut elimination. Downstream intuitionistic subformula corollary remains restricted to N1i/N2i.

Reason: The preceding N2-to-G2 translation and sequent cut-elimination results supply the classical case. The intuitionistic subformula corollary has its separate restricted hypotheses.

## OLP-0680-D1

Case: Proof-theory connective basis under standalone primitive tags

Options: add new primitive rules and redo all structural proofs / specify the basis used by the displayed systems

Decision: Treat top and iff as explicit abbreviations throughout this proof-theory development

Reason: The displayed rules and induction cases cover falsity, negation, conjunction, disjunction, implication and quantifiers; the definitional expansion preserves classical, intuitionistic and minimal meanings. The convention is stated in the part driver and every relevant standalone chapter introduction.

## OLP-0686-D1

Case: Proof-theory connective basis under standalone primitive tags

Options: add new primitive rules and redo all structural proofs / specify the basis used by the displayed systems

Decision: Treat top and iff as explicit abbreviations throughout this proof-theory development

Reason: The displayed rules and induction cases cover falsity, negation, conjunction, disjunction, implication and quantifiers; the definitional expansion preserves classical, intuitionistic and minimal meanings. The convention is stated in the part driver and every relevant standalone chapter introduction.

## OLP-0688-D1

Case: Scope of the proofs-to-terms proposition and tN2ip grammar

Options: add a repeated propositional qualifier / retain the scope fixed by the local grammar

Decision: The section closes by explicitly defining the governing propositional tN2ip rules. Generic N2i abbreviations are read in that established scope. On consulting the associated historical narrative, withdrew a provisional extra scope sentence and source-erratum classification as unnecessary.

Reason: The section explicitly gives the governing propositional tN2ip rules. Full rereading of the historical narrative confirmed that its generic N2i notation is already locally scoped; the provisional extra source-error claim was withdrawn.

## OLP-0687-D1

Case: Justification for normalization of the typed term system

Options: retain the invalid global-redex-rank induction / use the checked containing typed reduction system

Decision: Retain the existing external-theorem repair. Direct primary-source applicability check: Makoto Tatsuta, Second order permutative conversions with Prawitz’s strong validity, Progress in Informatics 2 (2005), 41–56, DOI 10.2201/NiiPi.2005.2.4; https://www.nii.ac.jp/pi/n2/2_41.pdf; SHA-256 75e4399f5bdeedb2550da9e62b3c89f95bf51901c2387d800db08553bb541e0e; used printed pp.43–44 and55. Source file stored outside deliverables. Pair/projection and sum tags map 1/2 to 0/1; lambda, application, case and falsity elimination match. No additional falsity reductions are assumed.

Reason: The primary paper was directly read at the cited pages and its constructors and reductions were matched to this system. This establishes applicability of its theorem without claiming an independently reconstructed normalization proof.

## OLP-0687-D2

Case: Evidence supplied for local confluence

Options: claim a complete new critical-pair proof / retain the corrected illustrative proof and state the external support precisely

Decision: Retain the source illustrative proof with its corrected projection result. Primary paper remark p.44 also states Church–Rosser for the containing reduction system. No exhaustive independently certified critical-pair proof is claimed.

Reason: The displayed projection example is repairable, and the cited paper states Church–Rosser for the containing calculus. This audit did not independently enumerate every critical pair, so its evidential claim is deliberately limited.

## OLP-0653-D1

Case: Use of unavailable historical secondary evidence

Options: treat the absent historical review as checked / rely on available source and narrative evidence

Decision: Missing historical SEMANTIC_REVIEW_LEGACY_NONSTANDARD_ARITHMETIC.md was searched by filename and is not present. Fresh comparison used the archived actual English/Bengali units and available proof-opening narrative; no missing-file audit is claimed.

Reason: The named historical file was searched for and was absent. Current English and Bengali and the available proof-opening narrative were actually reread; no review of an unavailable file is claimed.

## OLP-0653-D2

Case: Isomorphism scope for countable nonstandard arithmetic models

Options: assert arithmetic isomorphism / restrict the isomorphism claim to the order reduct

Decision: The countable nonstandard models are isomorphic only after reduct to the order language. Full arithmetic non-isomorphism and the finite/cofinite exercise are retained, with no duplicated detached chapter imported.

Reason: The block decomposition classifies only the linear order. Arithmetic operations can distinguish models with the same order type, and the surrounding non-isomorphism discussion and exercise remain relevant.

## OLP-0220-D1

Case: Value of the sequence-code bound at empty length

Options: read ordinary k−1 as implicit truncated subtraction / give an explicit zero-length clause

Decision: Define sequenceBound(x,0)=1 and use the original formula only for k>0

Reason: The text uses a distinct truncated-subtraction symbol elsewhere, and the earlier convention allows both 0 and 1 as empty codes. An explicit clause is total, primitive recursive, and directly bounds both.

## OLP-0239-D1

Case: BN-SRC-149 empty case

Options: retain source-error accusation / retain clarification without accusation

Decision: Retain clarification; remove accusation

Reason: EFR-016 class c explicitly applies the earlier nowhere-defined function remark here.

## OLP-0248-D1

Case: BN-SRC-157 strict-increase scope

Options: joint-definedness antecedent / source nested condition

Decision: Restore source nested condition

Reason: Nowhere-defined function satisfies the former vacuously but fails the latter for y=0,y-prime=1; both define nontrivial index sets, so mathematical validity alone does not license replacing the source property.

## OLP-0254-D1

Case: EFR-342 unresolved Z3 location

Options: assert new historical correction / preserve pending verified evidence

Decision: Preserve source claim with unresolved status recorded

Reason: Supplied errata explicitly leaves this undecided; the accepted b patch changes only the plural possessive and other historical claims.

## OLP-0257-D1

Case: finite runs and absent output

Options: source-error claims / explicit conventions

Decision: Keep explicit conventions; remove categorical accusations

Reason: A finite sequence permits existing successor pairs only; output is defined by the stated final-tape equation when such O exists, as EFR-340 confirms.

## OLP-0258-D1

Case: BN-SRC-173 absent-output branch

Options: accuse source / explicit output convention

Decision: Retain the received branch as explicit failure to produce a numeral; remove accusation

Reason: EFR-340 treats the restrictive output definition as coherent. The explicit convention documents the received wording without claiming an English theorem is false.

## OLP-0267-D1

Case: BN176 versus EFR358 informal sketch

Options: categorical source error / explicit sketch expansion

Decision: Retain valid Bengali decoder details; remove the accusation

Reason: The theorem is correct and the source expressly glosses over implementation details. Checking and skipping the marker and accepting trailing blanks supplies those details without refuting the theorem.

## OLP-0268-D1

Case: BN177 notation accusation

Options: treat macros as different operations / inspect their definition

Decision: Reject the accusation and retain the valid received frown notation

Reason: The source macro definition is concat -> frown, and the proof prose explicitly invokes the same machine-combination construction.

## OLP-0271-D1

Case: Frame exercise order background

Options: read as pure logic / use the surrounding arithmetic-order axioms

Decision: State the surrounding order axioms explicitly

Reason: Distinct numeral indices need the earlier successor/order axioms to derive the comparison used by A. The exercise is understood in that governing construction; the clarification is not a refutation of the frame-preservation argument.

## OLP-0276-D1

Case: Historical Gödel summary and EFR130c

Options: call source false and omit nonrefutability / preserve historical claim with explicit intended truth assumptions

Decision: Preserve nonrefutability with the standard-model truth assumption explicit

Reason: The supplied errata classifies this as a historical overview, not a defective theorem. Consistency alone gives the usual nonprovability conclusion; truth of the axioms additionally precludes refuting the true consistency statement.

## OLP-0282-D1

Case: Recognizing arbitrary natural numbers as sequence codes

Options: rely on length alone / reconstruct the prime-power code

Decision: Use exact reconstruction for nonzero codes and explicitly admit the earlier empty code 0

Reason: OLP-0220 explicitly permits 0 and 1 as empty codes and fixes emptyseq=0. For x=10, the extracted initial segment reconstructs 2, not 10, so the exact guard still rejects the invalid extra factor. The original one-code normalization was an audit error and has been withdrawn.

## OLP-0286-D1

Case: Scope of LK code recognizer

Options: allow arbitrary formula sequents / follow the governing sentence calculus

Decision: Keep sentence sequents and require closed equality/substitution terms

Reason: The governing rules-and-proofs and quantifier rules explicitly use sentences and closed terms. Switching Sent to Frm would silently change the proof system.

## OLP-0287-D1

Case: Unlabelled assumptions and vacuous discharge

Options: treat 0 as an ordinary discharge label / reserve 0 for no discharge

Decision: Reserve 0 for no discharge and use positive labels for discharge

Reason: The coding definition and EFR125c explicitly impose this convention. Open assumptions must survive ordinary rules, and implication introduction may discharge zero assumptions.

## OLP-0287-D2

Case: Bounding the finite path search

Options: bound path code strictly by SubtreeSeq(d) / use a separate code bound from path length and entries

Decision: Use p_(d monus 1)^(d(d+1)) and a nonempty path of length at most d

Reason: Child codes strictly decrease, so each entry is at most d and there are at most d entries. This yields a PR bound independent of repeated entries in the cumulative subtree enumeration, and includes the one-leaf path.

## OLP-0288-D1

Case: Empty derivations versus proofs with an end-sentence

Options: reject empty derivations everywhere / permit an empty sequence as a derivation but require a nonempty proof in Prf

Decision: Require Seq for Deriv and len(x)>0 only for Prf

Reason: The finite-sequence definition can admit an empty derivation, but a proof of a designated sentence needs a last line. This preserves the broad derivation convention and prevents undefined end-line extraction.

## OLP-0288-D2

Case: Eigenconstant search when x is absent from A

Options: assume c occurs in the preceding formula / give a separate primitive-recursive fresh-constant bound

Decision: Use the maximum of the preceding formula code and an explicit fresh-constant bound

Reason: If x occurs freely, its substituted constant is in the preceding formula. Otherwise its value is unconstrained by that line: at most len(a)+len(b) constants are excluded, so among c0 through c_len(a)+len(b) a fresh one exists, with the stated code bound.

## OLP-0292-D1

Case: Zero divisor in the total remainder helper

Options: leave rem undefined at 0 / totalize it while retaining positive-divisor arithmetic

Decision: Use rem(0,y)=y and state positive moduli

Reason: The chapter constructs total functions by regular minimization; the zero input needs a value. Every actual beta divisor is 1+(i+1)d1>0, so this conventional extension changes none of the construction.

## OLP-0647-D1

Case: Converse representability theorem in the alternative section

Options: read any consistent theory without arithmetic assumptions / retain the surrounding Q-extension or interpretation scope

Decision: Read the converse for the Q-extending or Q-interpreting theories fixed in the paragraph

Reason: Proof search also uses provable separation of distinct numerals. A bare one-element consistent theory would represent every function; the paragraph has already fixed theories extending or interpreting Q, so the supplied EFR136 consistency condition is read within that governing scope.

## OLP-0297-D1

Case: Same consistency flaw in the duplicated 0297 and 0647 prose

Options: create a second new-errata item / associate both locations with EFR136

Decision: Associate this duplicate location with EFR136

Reason: The supplied list already identifies the mathematical flaw; the user excludes already-listed flaws from ENGLISH_ERRATA_NEW. The independent Bengali location still receives its own application record.

## OLP-0300-D1

Case: Bound term permitted to contain its own quantified variable

Options: accept the literal unrestricted definition / impose the standard independent-bound condition

Decision: Require x absent from t for both bounded quantifiers

Reason: Without this condition the stated Delta0 completeness theorem has the explicit N-plus-infinity Q-countermodel recorded in ENGLISH_ERRATA_NEW. The restriction restores the standard bounded class and the proof’s finite expansion argument.

## OLP-0300-D2

Case: Primitive connectives in the Delta0-completeness proof

Options: leave implicit reduction to a basis / supply all configured primitive cases

Decision: Use simultaneous truth/falsity induction and guarded missing cases

Reason: This preserves the configured language and makes every induction call apply to a smaller underlying formula without adding unsupported proof-system rules.

## OLP-0307-D1

Case: Complement of a theory as a set of sentence codes

Options: Treat the complement only within sentence codes / make the reduction total on all natural numbers

Decision: State the sentence restriction and give the nonsentence branch of the total reduction

Reason: This matches the previously established natural-number notion of many-one reduction and preserves the valid theorem without silently applying completeness to open formulas.

## OLP-0313-D1

Case: Informal second-incompleteness summary omits consistency

Options: Rely on the preceding discussion / state the indispensable qualifier explicitly

Decision: Add consistent to the introductory summary

Reason: Without the qualifier the literal sentence has the immediate inconsistent-theory counterexample. The correction aligns it with the chapter’s later exact theorem without expanding this introductory paragraph into a new theorem.

## OLP-0316-D1

Case: Universal assertion about Rosser provability in inconsistent theories

Options: Treat it as independent of proof coding / state its presentation dependence

Decision: Weaken the aside and include a direct-axiom coding counterexample

Reason: The chapter permits reasonable effective proof presentations. The all-sentences direct-axiom presentation refutes the universal aside; the specific Cond-based predicate is not claimed to have one-line axiom proofs.

## OLP-0319-D1

Case: Axiomatized versus effectively axiomatizable in the abstract second incompleteness theorem

Options: Keep the prior stronger Bengali premise / restore the English premise with directly assumed P1–P3

Decision: Restore axiomatized and reject BN247

Reason: The abstract proof requires only the fixed-point lemma, consistency and P1–P3. Effective axiomatizability is one way to obtain a suitable predicate, but its existence and properties are already hypotheses here.

## OLP-0319-D2

Case: Consistency sentence changes from 0=1 to bottom inside the proof

Options: Replace all occurrences of bottom / justify the internal equivalence

Decision: Retain the proof and supply the equivalence via Q, P1 and P2

Reason: This preserves the original propositional proof steps and distinguishes literal code identity from provable equivalence.

## OLP-0333-D1

Case: Candidate removes a historical correction note once the English itself is repaired.

Options: Retain obsolete note or accept candidate removal.

Decision: Accept removal and preserve provenance in the audit tables.

Reason: The updated reader must not imply that current English still has the fixed defect; the candidate explicitly supplies this synchronization.

## OLP-0334-D1

Case: Historical finding BN-SRC-257 wrongly claims a duplicate label.

Options: Keep renamed Bengali label or restore English label with withdrawal note.

Decision: Restore original label and revise the existing marked note to withdraw the collision claim.

Reason: olfileid scoping makes the English label unambiguous; rule 4 requires rejecting incorrect earlier findings.

## OLP-0338-D1

Case: Candidate removes obsolete BN-SRC-259/260 notes after English repairs.

Options: Keep outdated notes or accept candidate synchronization.

Decision: Accept removal; preserve finding history in KNOWHOW_APPLIED.

Reason: The reader should describe the current source accurately.

## OLP-0340-D1

Case: Received domain-continuum formula demands a bijection while French branch only needs an injection into a continuum-sized subset.

Options: Replace by minimal branch formula or retain existing correct stronger witness.

Decision: Retain existing bijection formula.

Reason: The two existential characterizations are equivalent here by cardinal comparison; no mathematical defect justifies discarding an already-correct received formula.

## OLP-0350-D1

Case: General partial closure demonstrations are not strict in undefined arguments.

Options: Add an ineffective strictness combinator, weaken the closure theorems, or repair dependency via direct Kleene normal-form search.

Decision: Use total primitive-recursive representations and a selector/fixed-point search for the main equivalence, then derive general partial closure.

Reason: This preserves true theorem statements and exercises while avoiding both undefined-argument erasure and circular proof dependencies.

## OLP-0395-D1

Case: Bochvar external-negation definability exercise

Options: ['Treat the question as assuming a definition exists', 'Retain the question and explicitly allow a negative answer']

Decision: Retain the question and allow an impossibility explanation.

Reason: Displayed not,+ and weak truth functions generate exactly eight unary maps; external negation (F,T,T) is absent. Evidence: records/checks/mvl_bochar_unary_closure.json. No unsupported English theorem-error claim is made from a question.

## OLP-0471-D1

Case: Current literature claim and supporting citation

Options: Universal nonexistence claim; restriction to this textbook calculus

Decision: Retain the restricted claim and original DOI link.

Reason: Publisher article Indrzejczak2016, Theorem2 p135, provides the standard cut-free calculus with extra rules; its comparison section identifies the older non-cut-free LK extension. No general nonexistence claim is warranted.

## OLP-0473-D1

Case: EFR-220 (c): final biconditional is a conjunction abbreviation

Options: Call the original rule false; preserve the abbreviation and add a guarded primitive variant

Decision: Preserve the valid defined-iff derivation and add the primitive-iff variant.

Reason: Current language permits both configurations; the new guard uses the actual LK Right-iff rule without changing the original conclusion or deleting either directional proof.

## OLP-0474-D1

Case: EFR-218 (c): no cut-free proof is a claim about this calculus

Options: All ordinary S5 calculi; this displayed LK extension

Decision: Explicitly say এখানে দেওয়া and choose the atomic instance witnessing the obstruction.

Reason: Other cut-free S5 calculi exist; the displayed Cut derivations and modal-context obstruction concern this particular rule set.

## OLP-0474-D2

Case: Scope of the 5 modal rule

Options: Euclidean frames alone; transitive Euclidean frames used in the listed combinations

Decision: State both frame hypotheses for the displayed context-preserving 5 rules.

Reason: Applied to Box p⇒Box p, this 5 rule yields axiom4. A merely Euclidean root may have an accessible cluster containing worlds not directly accessible from the root, so transitivity cannot be omitted.

## OLP-0579-D1

Case: Equivalent existing zero-base repair

Options: Replace by English split clause or retain uniform positive-index union

Decision: Retain the mathematically correct existing formula

Reason: User requires preserving valid earlier formula repairs; all zero/positive-base cases verified.

## OLP-0591-D1

Case: Earlier cardinal-successor tau start versus listed ordinal-successor repair

Options: Replace correct existing construction or preserve it

Decision: Preserve cardinal successor

Reason: Both satisfy the needed strict lower bound and normal-function fixed-point construction; no mathematical reason requires the cosmetic formula substitution.

## OLP-0622-D1

Case: Reviewer qualification or evidence boundary

Options: Not a new unresolved choice.

Decision: Read the complete supplied biographies-opening evidence note; its uncertainty boundary is retained. Do not present the unresolved illness-causation claim as newly verified.

Reason: Retained verbatim from the complete unit review; see that record for context and evidence.

## OLP-0624-D1

Case: Reviewer qualification or evidence boundary

Options: Not a new unresolved choice.

Decision: Primary evidence read: https://api.pageplace.de/preview/DT0400.9780080957746_A24386617/preview-9780080957746_A24386617.pdf (relevant printed vi–viii only); https://www.nacr.cz/labyrint/1945-rok-zlomu/kveten1945/08-05-1945 (arrival chronology).

Reason: Retained verbatim from the complete unit review; see that record for context and evidence.

## OLP-0624-D2

Case: Reviewer qualification or evidence boundary

Options: Not a new unresolved choice.

Decision: The camp description and the assertion that Nazi membership caused this particular detention remain unresolved; this review does not elevate absence from the cited preview into disproof.

Reason: Retained verbatim from the complete unit review; see that record for context and evidence.

## OLP-0625-D1

Case: Reviewer qualification or evidence boundary

Options: Not a new unresolved choice.

Decision: https://www.ias.edu/scholars/godel (doctorate 1930); https://academic.oup.com/book/55076 and https://academic.oup.com/book/55077 (publisher descriptions of the volume division).

Reason: Retained verbatim from the complete unit review; see that record for context and evidence.

## OLP-0625-D2

Case: Reviewer qualification or evidence boundary

Options: Not a new unresolved choice.

Decision: Preserve অসম্পূর্ণতা as the settled incompleteness term; completeness alone is পূর্ণতা.

Reason: Retained verbatim from the complete unit review; see that record for context and evidence.

## OLP-0626-D1

Case: Reviewer qualification or evidence boundary

Options: Not a new unresolved choice.

Decision: Fresh primary reading: https://celebratio.org/Noether_E/article/111/ (available memorial text; IAS passage). No full medical or unabridged archival record is claimed.

Reason: Retained verbatim from the complete unit review; see that record for context and evidence.

## OLP-0627-D1

Case: Reviewer qualification or evidence boundary

Options: Not a new unresolved choice.

Decision: Fresh primary registry reading: https://akademikus.mtak.hu/adatlap/peter-rozsa/ and https://akademikus.mtak.hu/adatlap/andics-erzsebet/.

Reason: Retained verbatim from the complete unit review; see that record for context and evidence.

## OLP-0628-D1

Case: Reviewer qualification or evidence boundary

Options: Not a new unresolved choice.

Decision: Fresh relevant primary passage: https://www.nasonline.org/wp-content/uploads/2024/06/robinson-julia.pdf, printed p. 3.

Reason: Retained verbatim from the complete unit review; see that record for context and evidence.

## OLP-0629-D1

Case: Reviewer qualification or evidence boundary

Options: Not a new unresolved choice.

Decision: Fresh archive catalogue excerpt: https://www.mcmaster.ca/russdocs/Feinberg%20RA1%20Catalogue.pdf, printed p. 216. Neither all 178 pages nor the underlying manuscripts were newly read.

Reason: Retained verbatim from the complete unit review; see that record for context and evidence.

## OLP-0631-D1

Case: Reviewer qualification or evidence boundary

Options: Not a new unresolved choice.

Decision: Fresh relevant primary/research pages: https://www.gchq.gov.uk/person/peter-twinn ; https://www.gchq.gov.uk/information/joan-clarke ; https://www.turing.org.uk/scrapbook/ww2.html. No entire Hodges book newly consulted.

Reason: Retained verbatim from the complete unit review; see that record for context and evidence.

## OLP-0632-D1

Case: Reviewer qualification or evidence boundary

Options: Not a new unresolved choice.

Decision: Fresh primary scholarly biographical article: https://www.deutsche-biographie.de/sfz143025.html (NDB 28, pp. 659–660). The post-1935 abandonment claim and pre-1910 rank wording were not independently refuted and are retained.

Reason: Retained verbatim from the complete unit review; see that record for context and evidence.

## OLP-0635-D1

Case: Reviewer qualification or evidence boundary

Options: Not a new unresolved choice.

Decision: The relative input-domain convention is implicit throughout this elementary real-analysis aside; no new topology excursus is inserted.

Reason: Retained verbatim from the complete unit review; see that record for context and evidence.

## OLP-0638-D1

Case: Reviewer qualification or evidence boundary

Options: Not a new unresolved choice.

Decision: The source statement is true; the two proof stages and the historical lack of Schröder–Bernstein are distinguished. No exercise solution added.

Reason: Retained verbatim from the complete unit review; see that record for context and evidence.

## OLP-0639-D1

Case: Reviewer qualification or evidence boundary

Options: Not a new unresolved choice.

Decision: The duplicated h3 drawing segment is visually idempotent and is not treated as a mathematical defect. No claim of a new full Rose paper reading; the supplied historical evidence note was read and the argument itself checked.

Reason: Retained verbatim from the complete unit review; see that record for context and evidence.

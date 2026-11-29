# Terminology decisions

The register is derived from all 447 supplied decision records and exact
literal counts across all 722 received Bengali units. A count is a substring
count, not a claim that every occurrence has that technical sense. Raw Open
Logic tokens are counted separately and have a shared expansion table.

The record's semicolon lists are not all parallel. T149, T227, T272, T287,
T289, T302, T303, T406 and T430 are parsed by explicit concept mapping. In
particular, T227 must not map soundness to deduction or completeness to
soundness. T232's rendering of axiomatizable as axiomatized is mathematically
incorrect and is superseded by স্বতঃসিদ্ধযোগ্য.

Use গঠন for logical structure and কাঠামো for modal frame. Use অপেক্ষক for
a mathematical function; the Open Logic `function` token denotes a function
symbol and therefore expands as অপেক্ষক সংকেত. The same distinction applies
to constant, predicate and identity tokens. Keep derivation (নিষ্পাদন) and
ordinary mathematical proof (প্রমাণ) distinct where the source distinguishes
them. Fullness/completeness uses পূর্ণ/পূর্ণতা; ordinary complete reading or a
finished action can still use সম্পূর্ণ. Context, not substring replacement,
determines whether a passage is an occurrence of a technical concept.

Nouns and inflected phrases share a term: যদি এবং কেবল যদি and তখনই এবং কেবল
তখনই are grammatical realizations of the same biconditional construction.
Singular/plural and case suffixes do not constitute competing terminology.
Likewise mathematical beta/alpha symbols remain protected notation even when
the same names are spelled out in Bengali prose.

Repeated concepts with competing supplied decisions are resolved in the
explicit OVERRIDES table in terminology.py. Existing attestation, avoidance of
concept collisions, and whole-edition frequency guide these resolutions. The
register cites the supplied evidence as inherited evidence; it never claims
that this run opened the underlying external scans. New derivations carry the
label “derived, not newly attested.” The register is refined as unit reading
reveals further concepts and contextual variants.

Extensionality has distinct source concepts: sets are determined by their members (সদস্যভিত্তিক সমতার নীতি), whereas the satisfaction extensionality/relevance theorem concerns dependence on symbol interpretations (ব্যাপ্তিগততা). These are separate sense-qualified entries, not competing names for one concept. The initial default ব্যপ্তিগততা was refined before revising set units. The English definition’s explicit member/element synonym is retained as a gloss; উপাদান is the running term.

## Whole-edition priority and prose audit

All 431 rows in `TRANSLATION_DECISION_PRIORITY.md` were read as concept/rendering
decisions. Their templated double-check question was answered by checking the
meaning of each listed concept, its competing ledger entries, the supplied
canon-passage descriptions, and the prose already reviewed in the unit lanes.
`records/translation_priority_reviews.json` preserves each original ID, its
inherited status/evidence, every supplied-to-decided mapping, and the resolution.
This is a terminology review; it does not promote a provisional record to
external attestation or stand in for the 722 separate sentence-by-sentence reviews.

The 681 short emphasis candidates extracted from the English were also read.
Technical concepts such as bare valid, model, eigenvariable, normalization,
associativity, and the four abstract-logic properties were added. Ordinary
emphasis (not, any, every, before, and similar words), publication titles, and
grammatical plural or inflected aliases were not invented as new concepts.
There are no index commands in the supplied units. All 68 configurable token
keys have a decided expansion.

### Deliberate scope distinctions

| English concept | Decided Bengali | Distinction |
|---|---|---|
| Structure / modal frame | গঠন / কাঠামো | An informal framework can still be কাঠামো. |
| Domain of a structure / domain of a function or relation | আধার / সংজ্ঞাক্ষেত্র | The coding relation's domain in0340 is not silently changed into the model domain. |
| Functional, higher-type noun / functional, relation adjective | ফাংশনাল / অপেক্ষকধর্মী | T115 and T324 have different mathematical types. |
| Modal frame condition / machine frame condition | কাঠামোর শর্ত / অপরিবর্তনশীলতার শর্ত | T225 describes unchanged tape cells. |
| Logical identity / identity function / algebraic identity element | অভিন্নতা / অভেদ অপেক্ষক / অভেদ উপাদান | The word identity has different concepts in these contexts. |
| Model reduct / lambda reduct | হ্রাসিত গঠন / হ্রাসিত পদ | A reduced lambda term is not a structure reduct. |
| Valuation / evaluation | সত্যমান-আরোপ / মূল্যায়ন | Evaluating a formula, an evaluation point, medical assessment, and পুনর্মূল্যায়ন retain their own meanings. |
| Conditional antecedent and consequent / sequent succedent | পূর্বপক্ষ ও অনুপক্ষ / উত্তরপক্ষ | The two right-side concepts are not conflated. |
| Tableau prefix / syntactic initial segment | পূর্বসূচি / প্রারম্ভিক খণ্ড or পূর্বাংশ | A meta-symbol's prefix marker remains an ordinary উপসর্গচিহ্ন. |
| Set / continuum / ordinary collection | সেট / সতত সমষ্টি / সমষ্টি | No blanket replacement of সমষ্টি. |
| Logical compactness / compact image | সংহতি / কম্প্যাক্ট প্রতিবিম্ব | A topological image is not an illustration. |

### Resolutions of competing entries

Induction uses **আরোহ**, with গাণিতিক, সরল, প্রবল, গঠনগত and ট্রান্সফাইনাইট
qualifiers. T424 explicitly records the induction chapter's choice and the
earlier removal of isolated আবেশ; the lane helper's contrary আবেশ substitutions
were withdrawn. Transfinite remains **ট্রান্সফাইনাইট**.

Validity uses **বৈধতা**, including সসীম বৈধতা, বৈধতা-অপেক্ষক and বৈধতার সিদ্ধান্ত
সমস্যা. Decidable/decidability use **নির্ণেয়/নির্ণেয়তা**. Axiomatizable and
axiomatized remain **স্বতঃসিদ্ধযোগ্য** and **স্বতঃসিদ্ধায়িত**, respectively.
Logical definability compounds use **সংজ্ঞেয়তা**, while a definition already
given can still be described as সংজ্ঞায়িত.

Linear and total order share **রৈখিক ক্রম**. Their two English names are preserved
only as introductory technical glosses in0016. The same convention gives graph
nodes the single running Bengali term **শীর্ষ**, retaining node/vertex as a
source-name gloss in0017. **পূর্ণ ক্রমিত ক্ষেত্র** means complete ordered field
and is protected from the unrelated total-order replacement. Discrete linear
order is **বিচ্ছিন্ন রৈখিক ক্রম**; কঠোর means strict, not discrete.

Concatenation uses **সংযুক্তি**; conjunction uses **সংযোজন**; union uses **সংযোগ**.
Reflexivity is **প্রতিবিম্বধর্ম**, atomic formula **পরমাণু সূত্র**, and a lemma
**সহায়ক উপপাদ্য**. Rule of inference and inference rule both use **অনুমানবিধি**.
The source abbreviation **hp** remains unchanged because both occurrences
immediately follow the full Bengali height-preserving definition.

Shared-head slash lists are expanded explicitly. “Positive/negative integer”
produces two full integer terms, and “truth table/truth function” produces
সত্যসারণি and সত্যমান-অপেক্ষক as individual entries. A residual redex and a newly
arising redex are separately **অবশিষ্ট রিডেক্স** and **নতুন উদ্ভূত রিডেক্স**.
The expanded source forms and the final choices remain separately visible.

### Application and limits of counts

The mechanical cascade excludes ambiguous bare words and adjective-to-noun
substitutions. Its lexical boundaries prevent changes such as পূর্ণ ক্রম inside
পূর্ণ ক্রমিত ক্ষেত্র or স্পষ্ট সংজ্ঞা inside সুস্পষ্ট সংজ্ঞা. Remaining ambiguous
occurrences were resolved by reading their immediate English/Bengali context.
Genitive and locative suffixes are checked explicitly: পরামিতির, পূর্বসূচির,
সংযুক্তির, অনুমানের/অনুমানে, অনুমিতির/অনুমিতিতে, and সহায়ক উপপাদ্যে are not
formed by blindly appending an old suffix to a new stem.

Every complete source-comment tail is preserved by the terminology passes.
Their non-Bengali formula/LaTeX skeleton is checked, and changed units are run
through `check_unit.py` again. Any new mathematical-string warning arising from
Bengali text inside an align/intertext span is explained in that unit's record.
Protected original comments can therefore contain older terminology without
becoming an unexplained competing rendering in the running text.

`TERMS.tsv` reports literal counts of each inventoried form in the received
edition and, separately, in the revised edition. They are reproducible string
counts, not disambiguated counts of concepts: comments, quoted aliases,
inflections and overlapping compounds can contribute. The evidence column
distinguishes inherited canon records from current derived choices. New terms
without direct supplied attestation are marked **derived, not attested**;
external pages have not been claimed as newly read for this terminology pass.

## Additional scoped compounds

The adjective **disjoint** remains **বিচ্ছিন্ন**, as recorded in the supplied evidence. **বিযুক্ত সংযোগ** and **বিযুক্ত যোগফল** are the fixed names of the tagged disjoint-union and disjoint-sum operations; those operation names do not require replacing every ordinary disjointness adjective.

**Combinatorics** is **সমাবেশতত্ত্ব**, **combinatorial** is **সমাবেশতাত্ত্বিক**, and **combinatorial arguments** is **সমাবেশতাত্ত্বিক যুক্তি**. These are derived terminology decisions, not newly attested quotations. The choice avoids using the conjunction root সংযোজন for the different combinatorial concept. The separately defined lambda-calculus **combinator** remains **সমাবেশক**. **Halting relation** is **থামার সম্পর্ক**, composed from the established halting and relation terms.

Tie-breaking between equally frequent supplied renderings is deterministic (literal count, shortest form, lexical order), after the explicit concept decisions and inherited-attestation preference. Exact counts are inventories, not a substitute for sense review.

## Final contextual concordance decisions

* **Injection** uses **একৈক অপেক্ষক**, following T037’s explicit normalization of mapping nouns to অপেক্ষক. T388’s একৈক চিত্রণ is harmonized with that attested noun decision; injective remains the adjective একৈক.
* **Open/closed tableaux and branches** use **উন্মুক্ত/বদ্ধ**. Natural-deduction **open assumptions** retain **খোলা অনুমিতি**, and closing/discharging them means অবমুক্ত করা. The source’s explicit definition-only synonym বন্ধ is retained at the discharge definition; ordinary closing of brackets, stopping a machine, and friendship are unrelated uses.
* **Member** in running mathematical prose uses **উপাদান**. The source’s definition-only synonym সদস্য in0005 and the fixed extensionality name সদস্যভিত্তিক সমতার নীতি are retained. Party/academy membership remains সদস্য.
* **Universal** in quantification and universal modal accessibility uses **সার্বিক**; the computability concept of universal functions, relations and machines uses **সার্বজনীন**. An ordinary general claim is not automatically a technical quantifier term.
* **Sum/product/empty types** use **যোগফল-টাইপ/গুণফল-টাইপ/শূন্য টাইপ**. These type constructors are different from mathematical sets; the Curry–Howard rules remain unchanged.
* **Future contingent** before an existing noun takes the adjective **ভবিষ্যৎ-সম্পর্কিত আপতিক**, while the standalone concept is ভবিষ্যৎ-সম্পর্কিত আপতিক বচন.
* Ordinary **evaluation**, reconsideration, historical appearance, a proof by cases, an organizational member, a general collection, and a statement’s converse implication are retained according to sense. Formal valuation, syntactic occurrence, mathematical set membership and semantic entailment use their settled technical terms.
* **Finite axiomatizability** names an ability and is **সসীম স্বতঃসিদ্ধযোগ্যতা**; the act/result of axiomatization remains স্বতঃসিদ্ধায়ন/স্বতঃসিদ্ধায়িত where that is the source meaning.

The final proofreading pass checks Bengali genitive and locative forms after the mechanical substitutions, including অনুমানের/অনুমানে, অনুমিতির/অনুমিতিতে, চলরাশির/চলরাশিতে, পূর্বধারণার/পূর্বধারণায় and সেটের.

## Function arguments and historical judgement terms

T036 explicitly separates **function argument** (**আর্গুমেন্ট**) from **logical argument** (**যুক্তি**). The final concordance corrects the few remaining term-model, constructor and typed-lambda input occurrences while retaining ordinary proof arguments. The corresponding macro-input explanation in0163 follows the same distinction. **Logic** in the Curry–Howard table heading names the discipline, hence যুক্তিবিদ্যা.

The Kantian judgement adjectives in0276 are **analytic = বিশ্লেষক** and **synthetic = সংশ্লেষক**; these scoped concepts do not replace the separate technical phrase **synthetic definition = সংশ্লেষমূলক সংজ্ঞা**. The arithmetical-hierarchy spelling is পাটিগাণিতিক স্তরক্রম.

The final token inventory also includes the new0319 token **axiomatized = স্বতঃসিদ্ধায়িত**. Token inventories normalize whitespace inside token keys, because line wrapping is not a different token name. Source files retain their original token syntax.

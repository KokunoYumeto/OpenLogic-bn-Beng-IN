<!-- olp-0c87d6b9-banner -->
> **2026-12-21 (`OpenLogic@0c87d6b9`, `zref-clever`):** `main` now holds the uniform `locale/bn` tree on upstream `0c87d6b9` (all 722 content units, 11 photo credits, `INDEX.md`, single root `latexmkrc`, and `textbooks/sets-logic-computation/`). See [`INDEX.md`](INDEX.md) and release [`v2026-12-21`](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN/releases/tag/v2026-12-21). The earlier `a699128f` branch is preserved at [`archive/edition-2026-12`](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN/tree/archive/edition-2026-12). AI translation and build checks by OpenAI Codex (`GPT-6.3 Astra`, reasoning effort max); public GitHub synchronization by `Gemini 4 Neon` (Google) at extra high effort. No independent human or native-speaker review is claimed.

# Open Logic — বাংলা

## সংকলন ও সংশোধন

OpenLogic-এর মধ্যে এই রিপোজিটরি locale/bn নামে ক্লোন করুন। নিচের নির্দেশগুলি সম্পূর্ণ পাঠ, ডিবাগ সংস্করণ এবং একটি অধ্যায় সংকলন করে। content/ ফাইলের সংশোধনের জন্য পুল রিকোয়েস্ট পাঠান। পরিভাষার জন্য TERMS.tsv দেখুন এবং “X শব্দটির অনুবাদ Y হওয়া উচিত” শিরোনামে প্রস্তাব দিন।

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -xelatex sets
latexmk -xelatex basics
```


# Open Logic — Bengali

Clone upstream OpenLogic, then clone this repository as `OpenLogic/locale/bn`. Start the following commands in `locale/bn`. The root `latexmkrc` selects xelatex; a command started in a content subdirectory names its engine explicitly. Install TeX Live with the packages and fonts in BUILD.md.

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -xelatex sets
latexmk -xelatex basics
```

Use the corresponding filename for any part, chapter, or standalone section. The files in `include/` are templates loaded by content files.

Send a pull request changing a file under `content/`. For a terminology correction, consult `TERMS.tsv`, identify the token and its `set_in` location, and open an issue saying “term X should be translated as Y”. `STATUS.tsv` records the source revision and hashes. The 2e19d095 English baseline hash records that commit; separately documented proposed corrections are part of the translation's provenance.

The original credits and licenses remain in this repository. This migration and its added documentation are AI-produced by GPT-6 Astra (ChatGPT Pro mode). No human review is claimed.

## Provenance and earlier instructions

The supplied release instructions and credits are preserved byte for byte:

- [README.md](edition/README.original.md)

The commands above use the current common layout. Historical release and packaging commands remain in those linked originals.

[Contribution guide](CONTRIBUTING.md) · [Terminology](TERMS.tsv) · [Source status](STATUS.tsv) · [Exact migration record](README_MIGRATION.json)

[Published editions](EDITIONS.tsv)

[Earlier migrated README, preserved exactly](edition/README.before-instruction-migration.md)

This documentation was finalized by GPT-6 Astra (ChatGPT Pro mode). AI-produced; no human review is claimed. New documentation: CC BY 4.0.


## আউটপুট ফাইল / Output filenames (26.12)

- `open-logic-complete-bn.pdf`
- `open-logic-debug-bn.pdf`

The source filenames stay unchanged. `latexmk` writes `<source>-bn.pdf`, including commands run in `content/`. The matching auxiliary files use the same suffix. Each driver supplies its original basename as `\oljobname`, so the complete-text tags are loaded.

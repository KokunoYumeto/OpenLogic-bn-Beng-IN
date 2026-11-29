# Title page of the revised PDF: credit line corrected (29 November 2026)

The revision run's build (`build/openlogic-bn-Beng-IN-complete.pdf` of the final, 897 pages, SHA-256
`6aa2729978ada7e1bfe60acc805582c67fe6af0d2d6dab61a878ce2f1e47b463`) printed on its title page
"এআই-সহায়ক অনুবাদ, সংশোধন ও স্বয়ংক্রিয় পর্যালোচনা" ("AI-assisted translation, revision and automated review"). The
translation, the revision and the review are AI work, so "AI-assisted" misdescribes them. The line now reads
"এআই-কৃত অনুবাদ, সংশোধন ও স্বয়ংক্রিয় পর্যালোচনা" ("translation, revision and automated review made by AI"), in the
build tools (`tools/prepare_full_edition.py`, `tools/build_full_semantic_reader.py`) and in the published PDF and LaTeX.

How the published PDF was made, by Claude Opus 5.5 (Anthropic) at effort max:
- the title page alone was compiled with XeLaTeX from the run's own preamble lines and the same Noto Serif Bengali
  2.001 fonts, and compared pixel by pixel with the run's page 1: the same but for the corrected line (the block of
  credit lines sits 0.36pt higher, the new glyphs being taller);
- its content stream and resources replaced those of page 1 in the run's PDF, the page object kept, so the outline and
  all destinations are as built; pages 2-897 are the run's, unchanged (their extracted text is identical);
- the generated LaTeX (`openlogic-bn-Beng-IN-complete-revised.tex` in the release) has the same one-line change.

Published PDF: 897 pages, SHA-256 `6dba17cc9f6bc8ac83d1d58b75c225424a6636bbf04dc26b02d9dd50d5e285da`.

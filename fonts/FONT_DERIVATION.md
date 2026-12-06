# Open Logic Bengali Serif

This renamed SIL OFL derivative combines Debian's Noto Serif Bengali and Noto Serif Latin coverage using FontTools Merger. The script font is first, preserving its shared glyph choices and shaping tables; Latin supplies codepoints it lacked. Regular and bold are merged separately. Both output header timestamps are deterministically fixed to the latest input modification timestamp; they are reproducibility metadata, not the run's actual creation time. No translated source text changes. Source and output hashes and complete input codepoint-presence checks are in records/FONT_DERIVATIONS.json. Rendering/shaping remains subject to the edition's visual checks.

Change the face selection in open-logic-layout-preamble.tex to use another font. The generation script is records/build_script_fonts.py; dependencies are FontTools and the recorded Debian fonts-noto-core package. The original Noto copyright and OFL text are retained in NOTO-LICENSE.txt.

This derivative also includes exactly U+2192 from Noto Sans Math Regular, under the same retained OFL. The source arrow outline, advance and side bearing are retained; its regular outline is used in both weights. The subset contains no other Unicode character and no OpenType layout or MATH tables. This supplies the literal text arrow reported by the complete debug build without changing a translated source file.

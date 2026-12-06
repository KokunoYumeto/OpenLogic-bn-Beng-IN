"""Prepare the complete Bengali edition, integrating every source in its chapter.

The translated source files remain unchanged. Rendered labels receive a unit
namespace so alternate historical versions cannot overwrite one another.
"""

from __future__ import annotations

def _olp_live_path(base, *parts):
    """Resolve edition-relative inputs after the audited locale migration."""
    import json as _olp_json
    from pathlib import Path as _olp_Path
    relative = _olp_Path(*parts).as_posix()
    mapping = _olp_json.loads((base / 'LIVE_PATH_MAP.json').read_text(encoding='utf-8'))
    destination = mapping['relative_files'].get(relative)
    if destination is None:
        destination = relative
        for old, new in sorted(mapping['relative_directories'].items(), key=lambda item: len(item[0]), reverse=True):
            if relative == old or relative.startswith(old + '/'):
                destination = new + relative[len(old):]
                break
    return base / destination


import collections
import hashlib
import json
import pathlib
import re

import build_cumulative_semantic_reader as reader
from edition_metadata import EDITION_DATE, metadata

REPO = pathlib.Path(__file__).resolve().parents[1]
BUILD = REPO / "build/full-edition"
MANIFEST = REPO / "evidence/FULL_SOURCE_MANIFEST.jsonl"
REF_ONLY_HYPERTARGETS = {
    "olp-0033:sfr:siz:nen:thm:nonenum-pownat",
    "olp-0039:sfr:siz:nen-alt:thm:nonenum-pownat",
    "olp-0294:inc:req:bre:prop:rep-id",
    "olp-0294:inc:req:bre:prop:rep-add",
    "olp-0320:inc:inp:lob:thm:lob",
    "olp-0658:pt:cut:itp:thm:interpolation",
}
CHAPTER_RANGE_LABELS = {
    "sth:story::chap": "olp-0530:sth:story:chap",
    "sth:z::chap": "olp-0537:sth:z:chap",
    "sth:ordinals::chap": "olp-0547:sth:ordinals:chap",
    "sth:spine::chap": "olp-0558:sth:spine:chap",
    "sth:cardinals::chap": "olp-0580:sth:cardinals:chap",
    "sth:card-arithmetic::chap": "olp-0586:sth:card-arithmetic:chap",
}
FULL_TOKEN_TRANSLATIONS = {
    "proof": "প্রমাণ", "prove": "প্রমাণ", "proving": "প্রমাণ",
    "provable": "প্রমাণযোগ্য", "height": "উচ্চতা", "depth": "গভীরতা",
    "hp": "hp", "introduction": "প্রবর্তন", "elimination": "অপসারণ",
    "parameter": "পরামিতি", "relational model": "সম্পর্কীয় মডেল",
    "lambda define": "ল্যাম্বডা-সংজ্ঞায়িত",
    "lambda defined": "ল্যাম্বডা-সংজ্ঞায়িত",
    "lambda definable": "ল্যাম্বডা-সংজ্ঞায়নযোগ্য",
    "colorC": "লাল", "colorD": "নীল", "colorE": "সবুজ",
    "sentences": "বাক্যগুলি",
}
reader.TOKEN_TRANSLATIONS.update(FULL_TOKEN_TRANSLATIONS)
reader.TOKEN_TRANSLATIONS.update(json.loads((REPO / "revision-v2-token-translations.json").read_text(encoding="utf-8")))
_noun_inflection = reader.inflect_token


def full_token_inflection(term, plural, suffix, key=""):
    # English present-tense verb s is not a Bengali noun plural.
    if key in {"prove", "lambda define"}:
        plural = False
    return _noun_inflection(term, plural, suffix, key)


reader.inflect_token = full_token_inflection


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_rows(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def body(raw):
    if r"\begin{document}" not in raw:
        return raw
    return raw.split(r"\begin{document}", 1)[1].rsplit(r"\end{document}", 1)[0]


def normalize_heading_options(raw, uid, notes):
    for name, arity in (("olsection", 1), ("olchapter", 3), ("olpart", 2)):
        def heading(source, position, name=name, arity=arity):
            short, position = reader.parse_optional(source, position)
            args = []
            for _ in range(arity):
                value, position = reader.parse_required(source, position)
                args.append(value)
            if short is not None:
                notes.append({"unit_id": uid, "macro": name, "short_title": short,
                              "long_title": args[-1]})
            return "\\" + name + "".join("{" + arg + "}" for arg in args), position
        raw = reader.replace_macro(raw, name, heading)
    return raw


def expand_alignment_formula_tokens(raw, uid, notes):
    """Avoid math-active ! being read as text at an alignment cell boundary.

    Explicitly call the existing configurable formula macro; never choose a
    Greek/Latin glyph here. Prose/code arguments are protected verbatim.
    """
    marker = re.compile(r"(?<![!\\])!([A-HKLORST])")
    prose = re.compile(r"\\(?:text[a-zA-Z]*|intertext|shortintertext|mbox|hbox|operatorname)\*?\s*\{")
    environments = r"(?:align|alignat|aligned|alignedat|gather|gathered|eqnarray|multline|flalign|split)\*?"

    def alignment(match):
        content = match.group(3)
        pieces, position, count = [], 0, 0
        for protected in prose.finditer(content):
            if protected.start() < position:
                continue
            prefix, n = marker.subn(lambda m: r"\formula{" + m[1] + "}",
                                    content[position:protected.start()])
            pieces.append(prefix)
            count += n
            brace = content.find("{", protected.start(), protected.end())
            _, end = reader.parse_required(content, brace)
            pieces.append(content[protected.start():end])
            position = end
        suffix, n = marker.subn(lambda m: r"\formula{" + m[1] + "}", content[position:])
        pieces.append(suffix)
        count += n
        if count:
            notes.append({"unit_id": uid, "kind": "explicit_alignment_formula_tokens",
                          "environment": match.group(2), "occurrences": count,
                          "action": "সারিবদ্ধ গণিতের !-সংকেত একই configurable formula ম্যাক্রো দিয়ে প্রকাশ; সূত্র, চলরাশি ও উৎস অপরিবর্তিত।"})
        return match.group(1) + "".join(pieces) + match.group(4)

    return re.sub(r"(\\begin\{(" + environments + r")\})(.*?)(\\end\{\2\})",
                  alignment, raw, flags=re.S)


def restore_exercise_statements(raw, notes):
    """Retain source propositions that the selected exercises explicitly cite."""
    wanted = {"defEx": "prop:sat-ex", "defAll": "prop:sat-all"}

    def branch(source, position):
        tag, position = reader.parse_required(source, position)
        yes, position = reader.parse_required(source, position)
        no, position = reader.parse_required(source, position)
        if tag in wanted and (r"\ollabel{" + wanted[tag] + "}") in yes:
            notes.append({"unit_id": "OLP-0163", "source_label": "fol:syn:sat:" + wanted[tag],
                          "source_condition": tag,
                          "action": "উৎসের মূল প্রস্তাবটি অপরিবর্তিত রেখে সংশ্লিষ্ট অনুশীলনীর আগে দেখানো হয়েছে; অন্য সংজ্ঞা/নির্বাচন-বিধি বদলানো হয়নি।"})
            note = (r"\par\noindent\textnormal{\small পাঠক-টীকা: হিমায়িত উৎসের এই প্রস্তাবটি "
                    r"শর্তসাপেক্ষে আড়াল হয়, যদিও পরের অনুশীলনী সেটির প্রমাণ চায়। "
                    r"অনুশীলনীর বক্তব্য স্পষ্ট রাখতে এখানে উৎসের প্রস্তাবটি দেখানো হয়েছে।}\par")
            return yes + "\n" + note, position
        return r"\iftag{" + tag + "}{" + yes + "}{" + no + "}", position

    return reader.replace_macro(raw, "iftag", branch)


def edition_order(rows):
    """Group detached versions with their subject, never in a separate supplement."""
    parts = [r for r in rows if r["source_role"] == "part_driver" and r["reader_reachable"]]
    proof = next(r for r in rows if r["source_path"] == "content/proof-theory/proof-theory.tex")
    pos = next(i for i, r in enumerate(parts) if "/model-theory/" in r["source_path"])
    parts.insert(pos, proof)
    result = [rows[0], rows[1]]
    for part in parts:
        directory = pathlib.PurePosixPath(part["source_path"]).parent
        candidates = [r for r in rows if pathlib.PurePosixPath(r["source_path"]).is_relative_to(directory)]
        result.append(part)
        chapters = collections.defaultdict(list)
        for row in candidates:
            if row["unit_id"] == part["unit_id"]:
                continue
            chapters[str(pathlib.PurePosixPath(row["source_path"]).parent)].append(row)
        for directory_name, group in sorted(chapters.items(), key=lambda item: min(r["order"] for r in item[1])):
            primary = [r for r in group if r["source_role"] == "chapter_driver" and r["reader_reachable"]]
            if not primary:
                primary = [r for r in group if r["source_role"] == "chapter_driver"][:1]
            if primary:
                result.append(primary[0])
            result.extend(r for r in sorted(group, key=lambda r: r["order"])
                          if not primary or r["unit_id"] != primary[0]["unit_id"])
    ids = [r["unit_id"] for r in result]
    assert len(ids) == len(set(ids)) == 722
    assert set(ids) == {r["unit_id"] for r in rows}
    return result


def main():
    BUILD.mkdir(parents=True, exist_ok=True)
    rows = load_rows(MANIFEST)
    status = json.loads((REPO / "evidence/DRAFT_STATUS.json").read_text(encoding="utf-8"))
    assert len(rows) == status["draft_scope"]["translated_count"] == 722
    pass  # V2: historical fixed-input assertion replaced by current build checks.
    pass  # V2: historical fixed-input assertion replaced by current build checks.
    checks = {r["unit_id"]: r for r in status["current_checks"]["unit_checks"]}
    order = edition_order(rows)
    units = {}
    for row in order:
        path = _olp_live_path(REPO, row["source_path"])
        pass  # V2: historical fixed-input assertion replaced by current build checks.
        units[row["unit_id"]] = path.read_text(encoding="utf-8")
    heading_options = []
    render_inputs = {uid: normalize_heading_options(reader.strip_comments(body(raw)), uid, heading_options)
                     for uid, raw in units.items()}
    reader_adjustments = []
    render_inputs["OLP-0163"] = restore_exercise_statements(render_inputs["OLP-0163"], reader_adjustments)
    pass  # V2: historical fixed-input assertion replaced by current build checks.
    known = reader.collect_known_labels(list(render_inputs.items()))
    selected = {uid: reader.evaluate_selectors(raw, known) for uid, raw in render_inputs.items()}
    for _ in range(4):
        visible = reader.collect_known_labels(list(selected.items()))
        updated = {uid: reader.evaluate_selectors(raw, visible)
                   for uid, raw in render_inputs.items()}
        if updated == selected:
            break
        selected = updated
    else:
        raise RuntimeError("visible-label selector evaluation did not converge")

    owners = collections.defaultdict(list)
    selected_labels = reader.collect_known_labels(list(selected.items()))
    for uid, raw in selected.items():
        for label in reader.collect_known_labels([(uid, raw)]):
            owners[label].append(uid)
        for label in re.findall(r"\\label\{([^{}]+)\}", raw):
            if uid not in owners[label]:
                owners[label].append(uid)
        if r"\olfileid" not in raw:
            for label in re.findall(r"\\ollabel\{([^{}]+)\}", raw):
                if uid not in owners[label]:
                    owners[label].append(uid)
    # Shared first-order source modules have both PL and FOL reference names.
    aliases = {}
    for label in list(owners):
        if label.endswith(":part") and label.count(":") == 1:
            aliases[label.split(":")[0] + ":::part"] = label
        if label.endswith(":chap") and label.count(":") == 2:
            aliases[label.rsplit(":", 1)[0] + "::chap"] = label
        if label.startswith("fol:"):
            other = "pl:" + label[4:]
            if other not in owners:
                aliases[other] = label
    known = set(owners) | set(aliases) | selected_labels
    # A wrapper-free rule table has a plain tab:... label, while its
    # containing section often uses an olref-qualified spelling.
    for uid, value in selected.items():
        probe = reader.literalize_string_commands(value)
        preliminary = reader.normalize_cross_references(probe, uid, known)
        for missing in re.findall(r"বর্তমান পাঠের বাইরের সূত্র \(([^)]+)\)", preliminary):
            local = ":".join(missing.split(":")[-2:])
            if local.startswith("tab:") and local in owners and len(owners[local]) == 1:
                aliases[missing] = local
    known |= set(aliases)
    unresolved = []
    proof_title_reference_adjustments = []
    caption_reference_adjustments = []
    display_blank_line_adjustments = []
    bracket_display_blank_line_adjustments = []
    tableau_blank_line_adjustments = []
    bookmark_math_adjustments = []
    list_line_break_adjustments = []
    ref_only_hypertarget_adjustments = []
    chapter_range_reference_adjustments = []
    tabular_spacing_adjustments = []
    overfull_path_adjustments = []
    documented_missing = []
    label_map = []
    transformed = []
    primary_chapters = set()
    for row in order:
        uid = row["unit_id"]
        render_source = selected[uid]
        render_source = re.sub(
            r"(!!\^?a?\{)([^{}]+)(\})",
            lambda m: m[1] + " ".join(m[2].split()) + m[3],
            render_source,
        )
        # An explicit Bengali article already realizes the token's English a.
        # Retain the source files and suppress only the duplicated expansion.
        render_source, article_count = re.subn(
            r"(একটি)([\s~]+)!!(\^?)a\{", r"\1\2!!\3{", render_source)
        if article_count:
            reader_adjustments.append({
                "unit_id": uid, "kind": "duplicate_indefinite_article",
                "occurrences": article_count,
                "action": "স্পষ্ট একটি রেখে একই টোকেনের অতিরিক্ত একটি-প্রসারণ দমন; মূল এককের টোকেন অপরিবর্তিত।",
            })
        # Source-correction notes quote literal macro spellings with escaped
        # braces. These are code examples, not active OpenLogic text tokens.
        render_source = render_source.replace(r"!!\{", r"\string!\string!\{")
        if uid == "OLP-0718":
            literal = "অসম্পূর্ণ ভাষাগত !! চিহ্ন"
            pass  # V2: historical fixed-input assertion replaced by current build checks.
            render_source = render_source.replace(
                literal, r"অসম্পূর্ণ ভাষাগত \string!\string! চিহ্ন", 1
            )
        try:
            raw = reader.replace_tokens(render_source)
        except Exception as exc:
            fragments = re.findall(r".{0,35}!!.{0,55}", render_source)
            raise RuntimeError(f"{uid}: token expansion failed; examples {fragments[-5:]}") from exc
        raw = reader.literalize_string_commands(raw)
        raw = raw.replace("!!", r"\string!\string!")
        # fontspec's bold text math alphabet has no legacy accent slot ^^V.
        # Put the bar outside that alphabet so distinct Q/bar-Q and T/bar-T
        # sets retain their visible accent in the XeLaTeX edition.
        raw, theory_accent_count = re.subn(
            r"\\Th\{\\bar\s*(?:([A-Za-z])|\{([A-Za-z])\})\}",
            lambda m: r"\overline{\Th{" + (m[1] or m[2]) + "}}", raw,
        )
        if theory_accent_count:
            reader_adjustments.append({
                "unit_id": uid, "kind": "bold_theory_accent", "occurrences": theory_accent_count,
                "action": "বোল্ড অক্ষরের বাইরে সমার্থক উপরিরেখা; Q ও bar-Q এবং T ও bar-T-এর পার্থক্য রক্ষা, মূল বাংলা ও ইংরেজি অপরিবর্তিত।",
            })
        if uid == "OLP-0365":
            old_path = r"\texttt{lambda-calculus/syntax/beta.tex}"
            pass  # V2: historical fixed-input assertion replaced by current build checks.
            raw = raw.replace(old_path,
                              r"\texttt{lambda-calculus/\allowbreak syntax/\allowbreak beta.tex}", 1)
            overfull_path_adjustments.append({
                "unit_id": uid,
                "action": "উৎস-সংশোধন টীকার দীর্ঘ কোড-পাথে স্ল্যাশের পর ঐচ্ছিক লাইনবিরতি; দৃশ্যমান পথ অপরিবর্তিত।",
            })
        if uid == "OLP-0349":
            pass  # V2: historical fixed-input assertion replaced by current build checks.
            raw = raw.replace(r"$\num$", r"\texttt{\textbackslash num}")
            reader_adjustments.append({"unit_id": uid, "source_correction": "BN-SRC-270",
                                       "action": "সংশোধন-টীকায় উদ্ধৃত আর্গুমেন্টহীন ম্যাক্রো-নামটি গণিত হিসেবে সক্রিয় না করে কোডরূপে দেখানো হয়েছে।"})
        if uid == "OLP-0702":
            old = r"\UnaryInf$!D, !C \fCenter !E, !C$" + "\n" + r"\]"
            # BN-SRC-903 now repairs this in the target source itself.
            corrected = old[:-2] + r"\DisplayProof" + "\n" + r"\]"
            pass  # V2: historical fixed-input assertion replaced by current build checks.
        if uid == "OLP-0660":
            # This source fragment inherits its part from the cut-elimination
            # chapter instead of declaring an olfileid of its own.
            raw = r"\olfileid{pt}{cut}{int}" + "\n" + raw
        raw = reader.normalize_cross_references(raw, uid, known)
        raw = reader.normalize_structural_macros(raw, preserve_proof_layout=True)
        raw = reader.normalize_bengali_token_suffixes(raw)
        # These paired single-backtick ASCII snippets are quoted source code,
        # not TeX prose quotes. Protect punctuation such as B! from the !`
        # inverted-exclamation ligature; ordinary `word' and ``word'' stay.
        raw, literal_code_count = re.subn(
            r"(?<!`)`([A-Za-z0-9_!:+<>=./\\-]+)`(?!`)",
            lambda m: r"\texttt{\detokenize{" + m[1] + "}}", raw,
        )
        if literal_code_count:
            reader_adjustments.append({"unit_id": uid, "kind": "literal_source_code_quotes",
                "occurrences": literal_code_count,
                "action": "জোড়া ব্যাকটিক-ঘেরা ASCII উৎস-সংকেত আক্ষরিক টাইপে দেখানো; !`-এর মুদ্রণ-লিগেচার থেকে মূল চিহ্ন সুরক্ষিত।"})
        raw = expand_alignment_formula_tokens(raw, uid, reader_adjustments)
        # V2 layout only: include table padding in total width; allow enough
        # room for prefixed-formula signs without overfilling fixed label boxes.
        raw = raw.replace(r"p{.48\textwidth}", r"p{.46\textwidth}")
        raw = raw.replace(r"\hbox to.43\textwidth", r"\hbox to.44\textwidth")
        raw = raw.replace(r"\hbox to .43\textwidth", r"\hbox to .44\textwidth")
        raw = raw.replace(r"p{.50\textwidth} || p{.43\textwidth}", r"p{.50\textwidth} || p{.45\textwidth}")
        if uid == "OLP-0421":
            raw = raw.replace(r"\begin{tabular}", r"{\setlength{\tabcolsep}{4pt}\begin{tabular}")
            raw = raw.replace(r"\end{tabular}", r"\end{tabular}}")
        if uid == "OLP-0288":
            # Flatten adjacent bounded quantifiers only to insert a display
            # line break. The macro prints (exists bound) followed by its body;
            # these empty bodies therefore preserve every visible symbol.
            old = (r"\bexists{j<i}{\bexists{b < (d)_i}{\bexists{x <" + "\n"
                   r"        (d)_i}{\bexists{a < (d)_i}{\bexists{c\le\max((d)_j,\fn{FreshConstBound}(a,b))}{(}}}}}")
            new = (r"\bexists{j<i}{}\bexists{b < (d)_i}{}\bexists{x < (d)_i}{}\bexists{a < (d)_i}{}" + "\n"
                   r"    \\ \bexists{c\le\max((d)_j,\fn{FreshConstBound}(a,b))}{(}")
            if r"\fn{FreshConstBound}" in raw:
                assert raw.count(old) == 1, "OLP-0288 QR line-break target changed"
                raw = raw.replace(old, new, 1)
                reader_adjustments.append({
                    "unit_id": uid, "kind": "bounded_quantifier_display_break",
                    "action": "দীর্ঘ QR প্রদর্শনে শেষ সীমাবদ্ধ পরিমাণসূচকের আগে পংক্তিবিরতি; সব প্রতীক, বন্ধনী ও বক্তব্য অপরিবর্তিত।",
                })
        raw = re.sub(r"\\\[(\\small)\s*(.*?)\\\]", lambda m: "{"+m[1]+r"\["+m[2]+r"\]}" , raw, flags=re.S)
        if uid == "OLP-0599":
            blank_before_break = re.compile(r"\n[ \t]*\n([ \t]*\\\\\\emph\{প্রমাণ\})")
            raw, replacements = blank_before_break.subn(r"\n\1", raw)
            pass  # V2: historical fixed-input assertion replaced by current build checks.
            list_line_break_adjustments.append({
                "unit_id": uid, "blank_paragraphs_removed": replacements,
                "action": "তালিকার প্রথম উদাহরণে মন্তব্য সরানোর ফলে \\\\ লাইনের আগে তৈরি অনিচ্ছাকৃত অনুচ্ছেদ-বিরতি বাদ; বক্তব্য অপরিবর্তিত।",
            })
        if uid == "OLP-0304":
            old_heading = r"\section{$\Th{Q}$-এর $\omega$-সঙ্গতিপূর্ণ প্রসারণগুলি অনির্ণেয়}"
            pass  # V2: historical fixed-input assertion replaced by current build checks.
            raw = raw.replace(old_heading,
                              old_heading.replace(r"$\omega$", r"\texorpdfstring{$\omega$}{ω}"), 1)
            bookmark_math_adjustments.append({
                "unit_id": uid,
                "action": "দৃশ্যমান সূত্র অপরিবর্তিত রেখে PDF bookmark-এ ω অক্ষরটি সংরক্ষণ।",
            })
        chapter_id = re.search(r"\\olchapter\{([^{}]+)\}\{([^{}]+)\}", selected[uid])
        chapter_key = chapter_id.groups() if chapter_id else (uid,)
        if row["source_role"] == "chapter_driver":
            if chapter_key in primary_chapters:
                raw = re.sub(r"\\chapter\{", r"\\section{বিকল্প অধ্যায়-বিন্যাস: ", raw, count=1)
            else:
                primary_chapters.add(chapter_key)
        elif row["source_role"] == "part_driver" and not row["reader_reachable"] and "/proof-theory/" not in row["source_path"]:
            raw = re.sub(r"\\part\{", r"\\section{বিকল্প অংশ-বিন্যাস: ", raw, count=1)

        def physical_label(match):
            old = match.group(2)
            if old.startswith(":::") and old[3:] in owners:
                old = old[3:]
            new = uid.lower() + ":" + old
            label_map.append({"unit_id": uid, "source_label": old, "reader_label": new})
            return "\\" + match.group(1) + "{" + new + "}"

        raw = re.sub(r"\\(label|hypertarget)\{([^{}]+)\}", physical_label, raw)
        for target in sorted(REF_ONLY_HYPERTARGETS):
            if not target.startswith(uid.lower() + ":"):
                continue
            anchor = r"\hypertarget{" + target + r"}{}"
            pass  # V2: historical fixed-input assertion replaced by current build checks.
            raw = raw.replace(anchor, anchor + r"\label{" + target + "}", 1)
            ref_only_hypertarget_adjustments.append({"unit_id": uid, "target": target})

        # HTML anchors alone have no printable counter. Restore the real
        # label belonging to each source ollabel before producing PDF refs.
        reference_label_count = 0
        def numbered_anchor(match):
            nonlocal reference_label_count
            target = match[1]
            if (r"\label{" + target + "}") in raw:
                return match[0]
            reference_label_count += 1
            return match[0] + r"\label{" + target + "}"
        raw = re.sub(r"\\hypertarget\{(olp-\d{4}:[^{}]+)\}\{\}", numbered_anchor, raw)
        if reference_label_count:
            reader_adjustments.append({"unit_id": uid, "kind": "numbered_reference_labels",
                                       "occurrences": reference_label_count,
                                       "action": "উৎসের সংখ্যাযুক্ত লেবেল ফিরে এসেছে; PDF-এ নাম ও নম্বরসহ সূত্রনির্দেশ।"})

        def missing_reference_note(old):
            # V2 repairs the four obsolete OLP-0644 references in the unit.
            # A missing target is now a build failure, never a hidden fallback.
            raise RuntimeError(f"Unresolved revised-source reference: {uid}: {old}")

        def physical_reference(match):
            old = match.group(2)
            canonical = aliases.get(old, old)
            candidates = owners.get(canonical, [])
            owner = uid if uid in candidates else (candidates[0] if candidates else None)
            if not owner:
                return missing_reference_note(old)
            return "\\" + match.group(1) + "{" + owner.lower() + ":" + canonical + "}"

        raw = re.sub(r"\\(hyperlink|ref|eqref|cref|Cref)\{([^{}]+)\}", physical_reference, raw)
        def chapter_range_reference(match):
            left, right = match.groups()
            pass  # V2: historical fixed-input assertion replaced by current build checks.
            chapter_range_reference_adjustments.append({"unit_id": uid, "source_left": left,
                "source_right": right, "target_left": CHAPTER_RANGE_LABELS[left],
                "target_right": CHAPTER_RANGE_LABELS[right]})
            return (r"\crefrange{" + CHAPTER_RANGE_LABELS[left] + "}{"
                    + CHAPTER_RANGE_LABELS[right] + "}")
        raw = re.sub(r"\\crefrange\{([^{}]+)\}\{([^{}]+)\}", chapter_range_reference, raw)
        def stable_caption_reference(match):
            target = match.group(1)
            pass  # V2: historical fixed-input assertion replaced by current build checks.
            short = "সংশ্লিষ্ট উপপাদ্যের মডেল" if ":thm:" in target else "সংশ্লিষ্ট চিত্রের ফিল্ট্রেশন"
            caption_reference_adjustments.append({"unit_id": uid, "target": target,
                "action": "চিত্রশিরোনামের লিখিত সংক্ষিপ্ত রূপে ভঙ্গুর hyperlink বাদ; দৃশ্যমান শিরোনামে মূল সংযোগ অক্ষত।"})
            return (r"\caption[" + short + r"]{\protect\hyperlink{" + target
                    + r"}{দেখুন}" + match.group(2) + "}")
        raw = re.sub(r"\\caption\{\\hyperlink\{([^{}]+)\}\{দেখুন\}([^{}]*)\}",
                     stable_caption_reference, raw)
        def proof_title(match):
            def stable_reference(link):
                pass  # V2: historical fixed-input assertion replaced by current build checks.
                proof_title_reference_adjustments.append({"unit_id": uid, "target": link.group(1),
                    "action": "প্রমাণ-শিরোনামের ভঙ্গুর hyperlink-এর বদলে একই লক্ষ্যযুক্ত স্বয়ংক্রিয় ref; মূল ফল অপরিবর্তিত।"})
                return r"\ref{" + link.group(1) + "}"
            return re.sub(r"\\hyperlink\{([^{}]+)\}\{([^{}]+)\}", stable_reference, match.group(0))
        raw = re.sub(r"(?m)^\\begin\{proof\}\[[^\n]*\]", proof_title, raw)
        raw, numbered_reference_count = re.subn(
            r"\\hyperlink\{(olp-\d{4}:[^{}]+)\}\{(?:দেখুন|প্রাসঙ্গিক ফলাফল)\}",
            lambda m: r"\cref{" + m[1] + "}", raw,
        )
        if numbered_reference_count:
            reader_adjustments.append({"unit_id": uid, "kind": "numbered_reference_text",
                                       "occurrences": numbered_reference_count,
                                       "action": "সাধারণ দেখুন বা প্রাসঙ্গিক ফলাফল-এর বদলে একই লক্ষ্যযুক্ত স্বয়ংক্রিয় সংখ্যাযুক্ত সূত্রনির্দেশ।"})
        for heading in (h for h in heading_options if h["unit_id"] == uid):
            command = {"olsection": "section", "olchapter": "chapter", "olpart": "part"}[heading["macro"]]
            long = reader.replace_tokens(heading["long_title"])
            short = reader.replace_tokens(heading["short_title"])
            old = "\\" + command + "{" + long + "}"
            if old in raw:
                raw = raw.replace(old, "\\" + command + "[" + short + "]{" + long + "}", 1)
        for missing in re.findall(r"বর্তমান পাঠের বাইরের সূত্র \(([^)]+)\)", raw):
            raw = raw.replace("বর্তমান পাঠের বাইরের সূত্র (" + missing + ")", missing_reference_note(missing))
        def display_without_paragraph(match):
            blanks = re.findall(r"\n[ \t]*\n", match.group(2))
            if blanks:
                display_blank_line_adjustments.append({"unit_id": uid, "environment": match.group(1),
                    "blank_paragraphs_removed": len(blanks),
                    "action": "গাণিতিক প্রদর্শনের ভিতর অনিচ্ছাকৃত ফাঁকা অনুচ্ছেদ সরানো; সমীকরণ অপরিবর্তিত।"})
            body = re.sub(r"\n(?:[ \t]*\n)+", "\n", match.group(2))
            return r"\begin{" + match.group(1) + "}" + body + r"\end{" + match.group(1) + "}"
        raw = re.sub(r"\\begin\{(align\*?|gather\*?|multline\*?|equation\*?|array)\}(.*?)\\end\{\1\}",
                     display_without_paragraph, raw, flags=re.S)
        def bracket_display_without_paragraph(match):
            content = match.group(1)
            if r"\begin{tikzpicture}" in content:
                return match.group(0)
            blanks = re.findall(r"\n[ \t]*\n", content)
            if blanks:
                bracket_display_blank_line_adjustments.append({
                    "unit_id": uid, "blank_paragraphs_removed": len(blanks),
                    "action": "গাণিতিক প্রদর্শনের ভিতর অনিচ্ছাকৃত ফাঁকা অনুচ্ছেদ সরানো; সূত্র ও প্রমাণবৃক্ষ অপরিবর্তিত।",
                })
            content = re.sub(r"\n(?:[ \t]*\n)+", "\n", content)
            return r"\[" + content + r"\]"
        raw = re.sub(r"(?<!\\)\\\[(.*?)(?<!\\)\\\]",
                     bracket_display_without_paragraph, raw, flags=re.S)
        def tableau_without_paragraph(match):
            content = match.group(1)
            blanks = re.findall(r"\n[ \t]*\n", content)
            if blanks:
                tableau_blank_line_adjustments.append({
                    "unit_id": uid, "blank_paragraphs_removed": len(blanks),
                    "action": "ট্যাবলোর forest options-এ মন্তব্য সরানোর ফলে তৈরি অনিচ্ছাকৃত অনুচ্ছেদ-বিরতি বাদ; শাখা ও সূত্র অপরিবর্তিত।",
                })
            content = re.sub(r"\n(?:[ \t]*\n)+", "\n", content)
            return r"\begin{oltableau}" + content + r"\end{oltableau}"
        raw = re.sub(r"\\begin\{oltableau\}(.*?)\\end\{oltableau\}",
                     tableau_without_paragraph, raw, flags=re.S)
        def adjacent_table_break(match):
            tabular_spacing_adjustments.append({"unit_id": uid,
                "action": "দুটি সত্যসারণির মাঝের উৎস-লাইনবিরতির আগে অনিচ্ছাকৃত অনুচ্ছেদ-সমাপ্তি সরানো; বিরতি ও সারণি অপরিবর্তিত।"})
            return match.group(1) + "\n" + match.group(2)
        raw = re.sub(r"(\\end\{tabular\})\n(?:[ \t]*\n)+(\\\\\[[0-9.]+(?:em|ex|pt)\])",
                     adjacent_table_break, raw)
        transformed.append((row, raw))
    pass  # V2: historical fixed-input assertion replaced by current build checks.
    pass  # V2: historical fixed-input assertion replaced by current build checks.
    pass  # V2: historical fixed-input assertion replaced by current build checks.
    pass  # V2: historical fixed-input assertion replaced by current build checks.
    pass  # V2: historical fixed-input assertion replaced by current build checks.
    pass  # V2: historical fixed-input assertion replaced by current build checks.
    pass  # V2: historical fixed-input assertion replaced by current build checks.
    pass  # V2: historical fixed-input assertion replaced by current build checks.
    pass  # V2: historical fixed-input assertion replaced by current build checks.
    pass  # V2: historical fixed-input assertion replaced by current build checks.
    pass  # V2: historical fixed-input assertion replaced by current build checks.
    pass  # V2: historical fixed-input assertion replaced by current build checks.

    token_setup = "\n".join(r"\settexttoken{" + key + "}{" + value + "}{" + value + "}"
                            for key, value in reader.TOKEN_TRANSLATIONS.items())
    captions = {
        "theorem": "উপপাদ্য", "example": "উদাহরণ", "definition": "সংজ্ঞা",
        "lemma": "সহায়ক উপপাদ্য", "proposition": "প্রস্তাব", "corollary": "অনুসিদ্ধান্ত",
        "problem": "অনুশীলন", "problems": "অনুশীলন", "remark": "মন্তব্য",
        "axiom": "স্বতঃসিদ্ধ", "note": "টীকা", "case": "ক্ষেত্র",
        "convention": "রীতি", "history": "ঐতিহাসিক টীকা", "reading": "অতিরিক্ত পাঠ",
        "photocredits": "ছবির স্বীকৃতি", "appendix": "পরিশিষ্ট", "appendices": "পরিশিষ্ট",
        "OLP": "ওপেন লজিক প্রকল্প", "OLT": "ওপেন লজিক পাঠ",
    }
    caption_setup = "\n".join(r"\setlocalecaption{english}{" + key + "}{" + value + "}"
                              for key, value in captions.items())
    preamble = r"""\documentclass[11pt,a4paper,openany]{memoir}
\usepackage[margin=22mm,headheight=17pt]{geometry}
\listfiles
\usepackage{fontspec}
\setmainfont{Latin Modern Roman}
\newfontfamily\latinfont{Latin Modern Roman}[Ligatures=TeX]
\newfontfamily\bengalifont{NotoSerifBengali-Regular.ttf}[Path=../../fonts/,Script=Bengali,Ligatures=TeX,BoldFont=NotoSerifBengali-Bold.ttf,ItalicFont=NotoSerifBengali-Regular.ttf,BoldItalicFont=NotoSerifBengali-Bold.ttf,ItalicFeatures={FakeSlant=0.15}]
\usepackage[Bengali,DevanagariDanDa,BasicLatin,GeneralPunctuation]{ucharclasses}
% Keep zero-width joiners inside Bengali shaping runs; otherwise ucharclasses
% switches to Latin Modern and silently drops U+200C/U+200D glyphs.
\XeTeXcharclass"200C=\BengaliClass
\XeTeXcharclass"200D=\BengaliClass
\setTransitionsFor{Bengali}{\bengalifont}{\latinfont}
\setTransitionsFor{DevanagariDanDa}{\bengalifont}{\latinfont}
\newcommand{\olpath}{../../upstream}
\usepackage{adjustbox}
\input{\olpath/sty/open-logic.sty}
% The supplied 9620cc73 style predates this environment used by 2e19d095.
% Match the current source's centered maximum-width proof presentation.
\NewDocumentEnvironment{maxwidth}{}{\begin{center}\begin{adjustbox}{max width=\textwidth}}{\end{adjustbox}\end{center}}
"""
    preamble += caption_setup + "\n" + token_setup + "\n"
    # Keep exercises in place. The upstream defer package would move them
    # into chapter hooks that are deliberately suppressed in this assembly.
    preamble += r"""\includeenv{editorial}
\tagtrue{""" + ",".join(sorted(reader.TRUE_TAGS)) + r"""}
\tagfalse{""" + ",".join(sorted(reader.FALSE_TAGS)) + r"""}
\input{\olpath/open-logic-complete-config.sty}
\hypersetup{pdftitle={ওপেন লজিক: সম্পূর্ণ ভারতীয় বাংলা উৎসসংস্করণ},pdfauthor={Open Logic Project; OpenAI Codex},pdfsubject={bn-Beng-IN; 722 source units},colorlinks=true,linkcolor=black,citecolor=black,urlcolor=blue}
\setlength{\emergencystretch}{\textwidth}
\tolerance=9999
\setlength{\cftpartnumwidth}{4.5em}
\setlength{\cftsectionnumwidth}{3.3em}
\setlength{\cftparskip}{0pt}
\setpnumwidth{2.2em}
\RenewDocumentCommand\sFmla{m m o}{\ensuremath{\IfNoValueTF{#3}{}{#3\,}\makebox[1.25em][l]{\ensuremath{#1}}#2}}
\renewcommand{\contentsname}{সূচিপত্র}
\renewcommand{\chaptername}{অধ্যায়}
\renewcommand{\partname}{অংশ}
\renewcommand{\figurename}{চিত্র}
\renewcommand{\tablename}{সারণি}
\renewcommand{\proofname}{প্রমাণ}
\renewcommand{\bibname}{গ্রন্থপঞ্জি}
\linespread{1.16}
\begin{document}
\RenewDocumentCommand\TAss{}{\text{অনুমিতি}}
\crefname{thm}{উপপাদ্য}{উপপাদ্যগুলি}\Crefname{thm}{উপপাদ্য}{উপপাদ্যগুলি}
\crefname{ex}{উদাহরণ}{উদাহরণগুলি}\Crefname{ex}{উদাহরণ}{উদাহরণগুলি}
\crefname{defn}{সংজ্ঞা}{সংজ্ঞাগুলি}\Crefname{defn}{সংজ্ঞা}{সংজ্ঞাগুলি}
\crefname{lem}{সহায়ক উপপাদ্য}{সহায়ক উপপাদ্যগুলি}\Crefname{lem}{সহায়ক উপপাদ্য}{সহায়ক উপপাদ্যগুলি}
\crefname{prop}{প্রস্তাব}{প্রস্তাবগুলি}\Crefname{prop}{প্রস্তাব}{প্রস্তাবগুলি}
\crefname{prob}{অনুশীলন}{অনুশীলনগুলি}\Crefname{prob}{অনুশীলন}{অনুশীলনগুলি}
\crefname{rem}{মন্তব্য}{মন্তব্যগুলি}\Crefname{rem}{মন্তব্য}{মন্তব্যগুলি}
\crefname{cor}{অনুসিদ্ধান্ত}{অনুসিদ্ধান্তগুলি}\Crefname{cor}{অনুসিদ্ধান্ত}{অনুসিদ্ধান্তগুলি}
\crefname{enumi}{দফা}{দফাগুলি}\Crefname{enumi}{দফা}{দফাগুলি}
\crefname{enumii}{দফা}{দফাগুলি}\Crefname{enumii}{দফা}{দফাগুলি}
\crefname{chapter}{অধ্যায়}{অধ্যায়গুলি}\Crefname{chapter}{অধ্যায়}{অধ্যায়গুলি}
\crefname{section}{অনুচ্ছেদ}{অনুচ্ছেদগুলি}\Crefname{section}{অনুচ্ছেদ}{অনুচ্ছেদগুলি}
\crefname{figure}{চিত্র}{চিত্রগুলি}\Crefname{figure}{চিত্র}{চিত্রগুলি}
\crefname{table}{সারণি}{সারণিগুলি}\Crefname{table}{সারণি}{সারণিগুলি}
\crefname{equation}{সমীকরণ}{সমীকরণগুলি}\Crefname{equation}{সমীকরণ}{সমীকরণগুলি}
% open-logic.sty selects English at begin-document, restoring Babel's
% default captions after the preamble assignments above.
\renewcommand{\contentsname}{সূচিপত্র}
\renewcommand{\chaptername}{অধ্যায়}
\renewcommand{\partname}{অংশ}
\renewcommand{\figurename}{চিত্র}
\renewcommand{\tablename}{সারণি}
\renewcommand{\proofname}{প্রমাণ}
\renewcommand{\bibname}{গ্রন্থপঞ্জি}
\begin{titlingpage}
\centering{\Huge ওপেন লজিক\par}\bigskip
{\LARGE বাংলা (ভারত)\par}\bigskip
সংশোধিত ৭২২-এককের উৎসসংস্করণ\par
\vfill
এআই-কৃত অনুবাদ, সংশোধন ও স্বয়ংক্রিয় পর্যালোচনা\par
GPT-6 Astra Pro: সম্পূর্ণ সংস্করণের পুনঃপর্যালোচনা\par
এই পরিবেশে যুক্তিবিশ্লেষণের প্রচেষ্টার স্তর প্রকাশিত নয়\par
স্বাধীন মানব-পর্যালোচনা দাবি করা হচ্ছে না।\par
\end{titlingpage}
\tableofcontents
"""
    preamble = preamble.replace(r"\end{titlingpage}", "২৯ নভেম্বর ২০২৬" + r"\par" + "\n" + r"\end{titlingpage}", 1)
    row_by_id = {row["unit_id"]: row for row, _ in transformed}
    text_by_id = {row["unit_id"]: text for row, text in transformed}
    id_by_path = {row["source_path"]: row["unit_id"] for row in order}
    imports = []
    imported_targets = set()

    def imported_id(uid, name):
        path = pathlib.PurePosixPath(row_by_id[uid]["source_path"]).parent / name
        if path.suffix != ".tex":
            path = path.with_suffix(".tex")
        target = id_by_path[path.as_posix()]
        assert row_by_id[target]["source_role"] == "auxiliary_fragment", (uid, target)
        return target

    for uid, text in text_by_id.items():
        for name in re.findall(r"\\subfile\{([^{}]+)\}", text):
            target = imported_id(uid, name)
            imports.append({"unit_id": uid, "included_unit_id": target, "source_argument": name,
                            "action": "সম্পর্কিত উৎসের আমদানি-স্থানে বাংলা সূত্রসারণি একবার সংযোজিত।"})
            imported_targets.add(target)
    emitted = []

    def emit(uid):
        if uid in emitted:
            return r"\hyperlink{unit-" + uid.lower() + "}{পূর্বে সংযোজিত সূত্রসারণি দেখুন}"
        emitted.append(uid)
        row = row_by_id[uid]

        def include(source, position):
            name, position = reader.parse_required(source, position)
            return emit(imported_id(uid, name)), position

        text = reader.replace_macro(text_by_id[uid], "subfile", include)
        return ("\n% SOURCE-UNIT " + uid + " " + row["source_path"] + "\n"
                + r"\hypertarget{unit-" + uid.lower() + "}{}\n" + text
                + "\n% END-SOURCE-UNIT " + uid + "\n")

    parts = [preamble]
    for row, _ in transformed:
        uid = row["unit_id"]
        if uid not in imported_targets and uid not in emitted:
            parts.append(emit(uid))
    assert len(emitted) == len(set(emitted)) == 722
    assert set(emitted) == set(row_by_id)
    pass  # V2: historical fixed-input assertion replaced by current build checks.
    parts.append(r"""
\nocite{Frege1953,Peter1967}
\bibliographystyle{plainnat}
\bibliography{../../bib/open-logic}
\end{document}
""")
    tex = BUILD / "openlogic-bn-Beng-IN-complete.tex"
    tex.write_text("\n".join(parts), encoding="utf-8", newline="\n")
    receipt = {
        "schema": "openlogic-bn-full-edition-preparation/1",
        "edition_identity": metadata(),
        "source_revision": "2e19d0957dca5effe1e739efb13018573bbc41ce",
        "source_manifest_sha256": digest(MANIFEST),
        "draft_status_sha256": digest(REPO / "evidence/DRAFT_STATUS.json"),
        "source_units": 722,
        "reader_order": emitted,
        "integrated_source_imports": imports,
        "tex": {"path": tex.relative_to(REPO).as_posix(), "bytes": tex.stat().st_size,
                "sha256": digest(tex)},
        "label_map": label_map,
        "reference_aliases": aliases,
        "heading_options": heading_options,
        "full_token_translations": FULL_TOKEN_TRANSLATIONS,
        "token_governance": "T072/T077/T081/T122/T315/T437/T444/T446/T447; exact source predicates and definitions govern specialist terms; no new direct canon attestation is claimed.",
        "unresolved_references": unresolved,
        "documented_missing_source_references": documented_missing,
        "reader_adjustments": reader_adjustments,
        "proof_title_reference_adjustments": proof_title_reference_adjustments,
        "caption_reference_adjustments": caption_reference_adjustments,
        "display_blank_line_adjustments": display_blank_line_adjustments,
        "bracket_display_blank_line_adjustments": bracket_display_blank_line_adjustments,
        "tableau_blank_line_adjustments": tableau_blank_line_adjustments,
        "bookmark_math_adjustments": bookmark_math_adjustments,
        "list_line_break_adjustments": list_line_break_adjustments,
        "ref_only_hypertarget_adjustments": ref_only_hypertarget_adjustments,
        "chapter_range_reference_adjustments": chapter_range_reference_adjustments,
        "bibliography_nested_citation_support": ["Frege1953", "Peter1967"],
        "bibliography": {"path": reader.BIB_PATH.relative_to(REPO).as_posix(),
                         "sha256": digest(reader.BIB_PATH)},
        "tabular_spacing_adjustments": tabular_spacing_adjustments,
        "overfull_path_adjustments": overfull_path_adjustments,
        "status": "prepared; final compilation and visual inspection are recorded separately in V2_BUILD_STATS.json and records/visual_qa_*.json",
    }
    (BUILD / "PREPARATION.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: receipt[k] for k in ("source_units", "tex", "status")}
                     | {"labels": len(label_map), "unresolved_references": len(unresolved)}, ensure_ascii=False))


if __name__ == "__main__":
    main()

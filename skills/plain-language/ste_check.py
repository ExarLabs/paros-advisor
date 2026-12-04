#!/usr/bin/env python3
"""Plain-language check by ASD-STE100 Issue 9 writing rules (any language; passive hints for English and Hungarian).

Flags sentences longer than the limit (rules 5.1 and 6.3), paragraphs with more than
6 sentences (6.6), semicolons (8.1), telegraph arrows (4.2), em dashes and double hyphens
(house rule), and simple passive (3.6) or noun-chain (2.1, 3.7) hints.
Word count follows rules 8.5 to 8.7: text in parentheses counts as one word, a number with
its unit counts as one word, abbreviations, identifiers and hyphenated words count as one word.
It does not judge meaning. Standard library only.

  python3 ste_check.py <file|->  [--max 25] [--para 6]
Exit code: 0 = no problem found, 1 = at least one problem.
"""
import argparse
import re
import sys

ABBR = r"(?:pl|kb|stb|ill|vö|ún|dr|Dr|Mr|Ms|St|e\.g|i\.e|vs|ca|no|nr|sz|db|max|min)\."
UNITS = r"(?:%|°C|mm|cm|km|m|kg|g|ms|mp|perc|óra|nap|hét|KB|MB|GB|TB|Ft|HUF|RON|lej|EUR|USD|€|\$)"
HU_PASSIVE = re.compile(r"\b(került sor|kerül sor|került\w* (?:át|be|ki|fel|le)?\w*(?:ásra|ésre)|történt meg|lett (?:el|meg|ki|be)\w+va|van \w+va\b)", re.I)
EN_PASSIVE = re.compile(r"\b(?:is|are|was|were|be|been|being)\s+\w+ed\b", re.I)
NOUN_CHAIN = re.compile(r"(\b\w+(?:ás|és|ság|ség)\w*\b(?:\s+\w+){0,1}\s+\b\w+(?:ás|és|ság|ség)\w*\b(?:\s+\w+){0,1}\s+\b\w+(?:ás|és|ság|ség)\w*\b)", re.I)
ARROW = re.compile(r"->|→|=>")
WORD = re.compile(r"[0-9A-Za-zÀ-ÿŐőŰű%€$][0-9A-Za-zÀ-ÿŐőŰű'’\-/.,:%°]*")


def strip_markdown(text):
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)      # frontmatter
    text = re.sub(r"```.*?```", "", text, flags=re.S)               # code blocks
    text = re.sub(r"`[^`]*`", "X", text)                            # inline code = one word
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)            # links
    text = re.sub(r"^\s*>", " ", text, flags=re.M)                  # blockquote only; keep the "->" arrow
    text = re.sub(r"[*_#|]", " ", text)
    return text


def count_words(s):
    s = re.sub(r"\([^()]*\)", " X ", s)                             # rule 8.5: parentheses = one word
    s = re.sub(rf"(\d[\d.,]*)\s+{UNITS}(?=\W|$)", r"\1u", s)        # rule 8.6: number with unit = one word
    return len(WORD.findall(s))


def sentences(par):
    par = re.sub(ABBR, lambda m: m.group(0).replace(".", "§"), par)
    par = re.sub(r"(\d)\.(\d)", r"\1§\2", par)
    parts = re.split(r"(?<=[.!?…][\"”])\s+|(?<=[.!?…])\s+|\n\s*[-+]\s+|\n\s*\d+\.\s+", par)
    return [p.replace("§", ".").strip() for p in parts if p and WORD.findall(p)]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", help="text or markdown file, or - for standard input")
    ap.add_argument("--max", type=int, default=25, help="max words per sentence (default 25; use 20 for instructions)")
    ap.add_argument("--para", type=int, default=6, help="max sentences per paragraph (default 6)")
    a = ap.parse_args()
    raw = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8").read()

    problems = 0
    total = 0
    words_all = 0
    text = strip_markdown(raw)                                      # code and inline code are not prose
    if "\u2014" in text or re.search(r"(?<!-)--(?!-)", text):
        print("EM DASH: the text contains an em dash or a double hyphen")
        problems += 1
    for pi, par in enumerate(re.split(r"\n\s*\n", text), 1):
        sents = sentences(par)
        if not sents:
            continue
        if len(sents) > a.para and not re.search(r"^\s*(?:[-+]|\d+\.)\s", par, re.M):  # a list is not a paragraph
            print(f"PARAGRAPH {pi}: {len(sents)} sentences (at most {a.para})")
            problems += 1
        for s in sents:
            n = count_words(s)
            total += 1
            words_all += n
            flags = []
            hard = False
            if n > a.max:
                flags.append(f"{n} words")
                hard = True
            if ";" in s:
                flags.append("semicolon (8.1: write two sentences)")
                hard = True
            if ARROW.search(s):
                flags.append("arrow, telegraph style (4.2: write it with a verb)")
            if HU_PASSIVE.search(s) or EN_PASSIVE.search(s):
                flags.append("passive or impersonal form?")
            if NOUN_CHAIN.search(s):
                flags.append("noun chain?")
            if flags:
                problems += 1 if hard else 0
                print(f"[{', '.join(flags)}] {s[:220]}")
    avg = words_all / total if total else 0
    print(f"TOTAL: {total} sentences, average {avg:.1f} words, {problems} problems (limit: {a.max} words)")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()

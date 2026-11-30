#!/usr/bin/env python3
"""Sucht KI-typische Schreibmuster im LaTeX-Fliesstext.

Grundlage: references/ki-schreibmuster.md

Aufruf:
    ki-muster-check.py                      # main.tex und kapitel/*.tex
    ki-muster-check.py kapitel/kapitel5.tex # einzelne Dateien
    ki-muster-check.py -q                   # nur Zaehlung je Gruppe
"""
import glob
import re
import subprocess
import sys

GROUPS = [
    ("1.1 Bedeutung behaupten",
     r"(zentrale|entscheidende|wichtige|wesentliche|tragende) Rolle|von (entscheidender|zentraler|großer|besonderer) Bedeutung|Meilenstein|Wendepunkt|unterstreicht die|verdeutlicht die Bedeutung|wandelnden Landschaft"),
    ("1.2 Nachgeschobene Analyse",
     r", was (die|den|das|der) [^.]{0,60}(unterstreicht|verdeutlicht|hervorhebt|zeigt|belegt)|wodurch [^.]{0,80}(sichergestellt|gewährleistet|ermöglicht) wird|trägt (damit|somit|dadurch) zu"),
    ("1.3 Werbesprache",
     r"leistungsstark|nahtlos|innovativ|wegweisend|bahnbrechend|ganzheitlich|maßgeschneidert|reichhaltig|mächtig|hochmodern"),
    ("1.4 Vage Zuschreibung",
     r"Studien zeigen|Experten (betonen|sind sich)|in der Literatur wird (häufig|oft)|gilt als (etabliert|anerkannt)|wird zunehmend|eng(em)? (Zusammenhang|verknüpft|verbunden)"),
    ("1.5 Formelhafte Schlüsse",
     r"Zusammenfassend lässt sich|Insgesamt zeigt sich|Abschließend (bleibt|lässt)|Trotz dieser (Herausforderungen|Einschränkungen)|vielversprechend|bleibt abzuwarten"),
    ("1.6 Vorbehalt Quellenlage",
     r"begrenzte Informationen|nicht umfassend dokumentiert|soweit bekannt|nach aktuellem Kenntnisstand"),
    ("2.1 Überstrapazierte Wörter",
     r"vielschichtig|facettenreich|Spannungsfeld|Zusammenspiel|beleuchte[tn]|eintauchen|nicht zuletzt|maßgeblich"),
    ("2.2 Umschreibung für ist/hat",
     r"fungier(t|en) (dabei |damit |hier |somit )?als|dien(t|en) (dabei |damit |hier |somit )?als|stell(t|en) [^.]{0,60} dar[ .,;]|verfüg(t|en) über"),
    ("2.3 Negative Parallelismen",
     r"nicht nur [^.]{0,120}sondern|nicht bloß|nicht allein [^.]{0,80}sondern|weniger [^.]{0,60}als vielmehr|es geht nicht um"),
    ("2.7 Füllformeln",
     r"es ist wichtig zu|es sei darauf hingewiesen|hierbei ist anzumerken|lässt sich festhalten|in diesem Zusammenhang|im Rahmen (von|der|des|dieser)"),
    ("3   Gedankenstriche",
     r"—| – |[a-zäöü]---?[a-zäöü ]"),
    ("3   Markdown-Reste, Anführung",
     r"\*\*[^*]+\*\*|^#{1,4} |„|“|”"),
    ("4   Chat-Reste, Platzhalter",
     r"Ich hoffe, das|Gerne!|Natürlich!|Stand meines Wissens|utm_source|oaicite|turn0search|contentReference|einfügen\]|dd\.mm\.yyyy|N\.N\.|TODO"),
]


def main(argv):
    quiet = "-q" in argv
    files = [a for a in argv if a != "-q"]
    if not files:
        try:
            root = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
        except Exception:
            root = "."
        files = [f"{root}/main.tex"] + sorted(glob.glob(f"{root}/kapitel/*.tex"))
    lines = []
    for f in files:
        with open(f, encoding="utf-8") as fh:
            for no, line in enumerate(fh, 1):
                if not line.lstrip().startswith("%"):
                    lines.append((f.split("/")[-1], no, line.rstrip("\n")))
    total = 0
    for name, pattern in GROUPS:
        rx = re.compile(pattern, re.IGNORECASE)
        hits = [(f, no, m, line) for f, no, line in lines for m in rx.finditer(line)]
        total += len(hits)
        print(f"{len(hits):4d}  {name}")
        if quiet:
            continue
        for f, no, m, line in hits:
            a, b = max(0, m.start() - 50), min(len(line), m.end() + 50)
            print(f"        {f}:{no}  …{line[a:m.start()]}[{m.group(0)}]{line[m.end():b]}…")
        if hits:
            print()
    print(f"\n{total} Treffer in {len(files)} Dateien. Treffer sind Anlass zum Hinsehen, auffällig ist die Häufung.")


if __name__ == "__main__":
    main(sys.argv[1:])

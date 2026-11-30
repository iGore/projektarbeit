#!/usr/bin/env python3
"""Erzeugt pro Commit eine HTML-Datei mit den Aenderungen auf Wortebene.

Aufruf:
    python3 tools/aenderungen.py            # letzter Commit (HEAD)
    python3 tools/aenderungen.py abc1234    # bestimmter Commit
    python3 tools/aenderungen.py -n 5       # die letzten fuenf Commits

Ausgabe: Aenderungen/<Datum>_<Uhrzeit>_<Hash>.html und Aenderungen/index.html
Der Ordner ist in .gitignore eingetragen und bleibt lokal.
"""
import difflib
import html
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
OUT = ROOT / "Aenderungen"
TEXT_EXT = {".tex", ".bib", ".md", ".txt", ".yml", ".yaml", ".json", ".jsonc", ".py", ".sh", ".sty", ".cls", ".gitignore", ""}
MAX_TOKENS = 8000   # darueber kein Wortvergleich mehr, nur Block alt/neu
KEEP = 24           # unveraenderte Tokens, die um eine Aenderung herum sichtbar bleiben


def git(*args, check=True):
    r = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True)
    if check and r.returncode != 0:
        raise RuntimeError(r.stderr.decode("utf-8", "replace"))
    return r.stdout.decode("utf-8", "replace") if r.returncode == 0 else None


def blob(rev, path):
    out = git("show", f"{rev}:{path}", check=False)
    return out if out is not None else ""


def esc(s):
    return html.escape(s, quote=False)


def tokens(text):
    return re.findall(r"\s+|[^\s]+", text)


def equal_run(toks, first, last):
    """Unveraenderten Text ausgeben; lange Strecken einklappen."""
    text_len = len(toks)
    if text_len <= 2 * KEEP + 8:
        return esc("".join(toks))
    head = "" if first else esc("".join(toks[:KEEP]))
    tail = "" if last else esc("".join(toks[-KEEP:]))
    a = 0 if first else KEEP
    b = text_len if last else text_len - KEEP
    hidden = esc("".join(toks[a:b]))
    return f'{head}<span class="gap" title="Unveränderten Text einblenden">[…]</span><span class="hidden">{hidden}</span>{tail}'


def word_diff(old, new):
    a, b = tokens(old), tokens(new)
    if len(a) > MAX_TOKENS or len(b) > MAX_TOKENS:
        return f"<del>{esc(old)}</del><ins>{esc(new)}</ins>"
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    ops = sm.get_opcodes()
    out = []
    for i, (tag, i1, i2, j1, j2) in enumerate(ops):
        if tag == "equal":
            out.append(equal_run(a[i1:i2], i == 0, i == len(ops) - 1))
        else:
            if i2 > i1:
                out.append(f"<del>{esc(''.join(a[i1:i2]))}</del>")
            if j2 > j1:
                out.append(f"<ins>{esc(''.join(b[j1:j2]))}</ins>")
    return "".join(out)


HEADING = re.compile(r"\\(?:sub)*section\*?\{(.+?)\}\s*(?:\\label|$|%)|^#+\s+(.+)$|^@\w+\{([^,]+),")


def heading_for(lines, idx):
    for k in range(min(idx, len(lines) - 1), -1, -1):
        m = HEADING.search(lines[k])
        if m:
            return next(g for g in m.groups() if g)
    return ""


def file_diff(path, old, new):
    a, b = old.splitlines(), new.splitlines()
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    hunks, added, removed = [], 0, 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        old_txt, new_txt = "\n".join(a[i1:i2]), "\n".join(b[j1:j2])
        if not old_txt.strip() and not new_txt.strip():
            continue
        removed += i2 - i1
        added += j2 - j1
        if tag == "replace":
            body, kind, label = word_diff(old_txt, new_txt), "chg", "geändert"
        elif tag == "delete":
            body, kind, label = f"<del>{esc(old_txt)}</del>", "del", "entfernt"
        else:
            body, kind, label = f"<ins>{esc(new_txt)}</ins>", "ins", "neu"
        where = heading_for(b, j1) if b else heading_for(a, i1)
        line = j1 + 1 if tag != "delete" else i1 + 1
        hunks.append(
            f'<div class="hunk {kind}"><div class="meta"><span class="tag">{label}</span>'
            f'<span class="where">{esc(where)}</span><span class="line">Zeile {line}</span></div>'
            f'<div class="body">{body}</div></div>'
        )
    return hunks, added, removed


CSS = """
:root{--bg:#fafaf8;--fg:#1f2328;--mut:#6b7280;--card:#fff;--bd:#e3e3df;--del:#ffd9d6;--delfg:#8a1f17;--ins:#d3f5d6;--insfg:#0f5a1f;--acc:#b4530a}
@media (prefers-color-scheme:dark){:root{--bg:#16181c;--fg:#e6e6e3;--mut:#9aa0a8;--card:#1f2227;--bd:#33373e;--del:#5a211d;--delfg:#ffc9c4;--ins:#17431f;--insfg:#c4f2cb;--acc:#f0a35e}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.6 Georgia,'Iowan Old Style',serif}
main{max-width:980px;margin:0 auto;padding:28px 20px 80px}
h1{font:600 22px/1.3 -apple-system,system-ui,sans-serif;margin:0 0 6px}
h2{font:600 16px/1.3 ui-monospace,Menlo,monospace;margin:36px 0 10px;padding-bottom:6px;border-bottom:2px solid var(--bd)}
.sub,.meta,.bar,.stat,nav,table{font-family:-apple-system,system-ui,sans-serif}
.sub{color:var(--mut);font-size:14px}.stat{color:var(--mut);font-size:13px;font-weight:400;margin-left:8px}
.bar{position:sticky;top:0;background:var(--bg);padding:10px 0;margin:14px 0 0;border-bottom:1px solid var(--bd);font-size:14px;display:flex;gap:18px;flex-wrap:wrap;align-items:center;z-index:2}
.bar a{color:var(--acc);text-decoration:none}.bar label{cursor:pointer}
.hunk{background:var(--card);border:1px solid var(--bd);border-left:4px solid var(--acc);border-radius:6px;margin:12px 0;overflow:hidden}
.hunk.ins{border-left-color:#2e9e44}.hunk.del{border-left-color:#d1453b}
.meta{display:flex;gap:12px;align-items:baseline;font-size:12.5px;color:var(--mut);padding:7px 14px;border-bottom:1px solid var(--bd)}
.tag{text-transform:uppercase;letter-spacing:.06em;font-weight:600;font-size:11px}.where{flex:1;color:var(--fg)}
.body{padding:12px 14px;white-space:pre-wrap;overflow-wrap:anywhere}
del{background:var(--del);color:var(--delfg);text-decoration:line-through;text-decoration-thickness:1px;border-radius:3px;padding:0 1px}
ins{background:var(--ins);color:var(--insfg);text-decoration:none;border-radius:3px;padding:0 1px}
.gap{color:var(--acc);cursor:pointer;padding:0 6px;font-family:-apple-system,system-ui,sans-serif;font-size:13px}.hidden{display:none}
body.nurneu del{display:none}body.nurneu ins{background:none;color:inherit}
body.alles .gap{display:none}body.alles .hidden{display:inline}
table{border-collapse:collapse;width:100%;font-size:14.5px}td{padding:8px 10px;border-bottom:1px solid var(--bd);vertical-align:top}
td.d{white-space:nowrap;color:var(--mut)}td.h{font-family:ui-monospace,Menlo,monospace;font-size:13px}td a{color:var(--fg)}
"""

JS = """
document.addEventListener('click',e=>{if(e.target.classList.contains('gap')){e.target.nextElementSibling.classList.remove('hidden');e.target.remove()}});
function tg(c,on){document.body.classList.toggle(c,on)}
"""


def page(title, body):
    return (f'<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f"<title>{esc(title)}</title><style>{CSS}</style></head><body><main>{body}</main><script>{JS}</script></body></html>")


def render_commit(rev):
    sha, short, date, subject = git("show", "-s", "--format=%H%n%h%n%cd%n%s", "--date=format:%Y-%m-%d %H:%M", rev).strip().split("\n", 3)
    body_msg = git("show", "-s", "--format=%b", rev).strip()
    parent = f"{sha}^" if git("rev-parse", "--verify", "-q", f"{sha}^", check=False) else "4b825dc642cb6eb9a060e54bf8d69288fbee4904"
    names = [l.split("\t") for l in git("diff", "--name-status", "-M", parent, sha).strip().splitlines() if l]
    sections, nav, tot_a, tot_r = [], [], 0, 0
    for n, entry in enumerate(names):
        status, path = entry[0], entry[-1]
        old_path = entry[1] if status.startswith("R") else path
        if Path(path).suffix.lower() not in TEXT_EXT:
            sections.append(f'<h2 id="f{n}">{esc(path)}<span class="stat">Binärdatei oder nicht dargestellt ({esc(status)})</span></h2>')
            continue
        old = "" if status == "A" else blob(parent, old_path)
        new = "" if status == "D" else blob(sha, path)
        hunks, added, removed = file_diff(path, old, new)
        tot_a += added
        tot_r += removed
        note = {"A": "neue Datei", "D": "gelöscht"}.get(status[0], "")
        if status.startswith("R"):
            note = f"umbenannt von {old_path}"
        stat = f"{len(hunks)} Stellen, +{added} / −{removed} Zeilen" + (f", {note}" if note else "")
        nav.append(f'<a href="#f{n}">{esc(path)}</a>')
        sections.append(f'<h2 id="f{n}">{esc(path)}<span class="stat">{stat}</span></h2>' + "".join(hunks))
    head = (f"<h1>{esc(subject)}</h1><div class=\"sub\">{esc(date)} · Commit {esc(short)} · {len(names)} Dateien · +{tot_a} / −{tot_r} Zeilen</div>"
            + (f'<p class="sub">{esc(body_msg)}</p>' if body_msg else "")
            + '<div class="bar"><a href="index.html">← Übersicht</a>'
            + '<label><input type="checkbox" onchange="tg(\'nurneu\',this.checked)"> nur neue Fassung</label>'
            + '<label><input type="checkbox" onchange="tg(\'alles\',this.checked)"> unveränderten Text einblenden</label>'
            + " ".join(nav) + "</div>")
    OUT.mkdir(exist_ok=True)
    name = f"{date.replace(' ', '_').replace(':', '')}_{short}.html"
    (OUT / name).write_text(page(f"{date} · {subject}", head + "".join(sections)), encoding="utf-8")
    return name


def render_index():
    rows = []
    for f in sorted(OUT.glob("*_*.html"), reverse=True):
        m = re.search(r"<title>(.*?) · (.*?)</title>", f.read_text(encoding="utf-8"), re.S)
        if not m:
            continue
        short = f.stem.rsplit("_", 1)[-1]
        rows.append(f'<tr><td class="d">{m.group(1)}</td><td><a href="{f.name}">{m.group(2)}</a></td><td class="h">{short}</td></tr>')
    body = f"<h1>Änderungen an der Projektarbeit</h1><div class=\"sub\">Eine Datei pro Commit, neueste zuerst.</div><br><table>{''.join(rows)}</table>"
    (OUT / "index.html").write_text(page("Änderungen an der Projektarbeit", body), encoding="utf-8")


def main(argv):
    if argv[:1] == ["-n"]:
        revs = git("log", f"-{int(argv[1])}", "--format=%H").split()
    else:
        revs = argv or ["HEAD"]
    for rev in revs:
        print("Aenderungen/" + render_commit(rev))
    render_index()


if __name__ == "__main__":
    main(sys.argv[1:])

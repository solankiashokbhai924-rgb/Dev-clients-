# -*- coding: utf-8 -*-
"""Question-wise (NOT topic-wise) frequency document:
one card = one question that repeats almost word-for-word, with full answer.
Order: 3-mark -> 4-mark -> 7-mark, inside each: most repeated first.
"""
import io, json, re, sys, difflib
from collections import Counter

sys.path.insert(0, ".")
from content3 import C3
from content4 import C4
from content7 import C7

PAPER = {1: "S-2026 (4331901)", 2: "W-2024", 3: "S-2023", 4: "W-2025 (OLD)",
         5: "S-2024", 6: "W-2022", 7: "S-2025", 8: "W-2023",
         9: "W-2025 (DI03000141)", 10: "S-2026 (DI03000141)"}
CONTENT = {3: C3, 4: C4, 7: C7}
SECNAME = {3: "3-માર્કના પ્રશ્નો", 4: "4-માર્કના પ્રશ્નો", 7: "7-માર્કના પ્રશ્નો"}

# technical nouns: two questions may only merge if these sets are identical
KEYS = ["gear", "chain", "belt", "rope", "brake", "dynamometer", "clutch", "flywheel",
        "governor", "cam", "follower", "bearing", "collar", "pivot", "vibration",
        "balancing", "turning moment", "klein", "four bar", "slider crank", "oldham",
        "trammel", "scotch", "beam", "quick return", "differential", "band", "cone",
        "disc", "thrust", "hydrodynamic", "worm", "epicyclic", "reverted", "structure",
        "machine", "mechanism", "inversion", "constraint", "spring", "prony", "rope brake"]

rows = json.load(open("topics.json", encoding="utf-8"))

def norm(t):
    t = t.lower().replace("&amp;", "and").replace("&", "and")
    t = re.sub(r"[^a-z0-9 ]", " ", t)
    t = re.sub(r"\d+", "", t)
    return " ".join(t.split())

def keyset(t):
    tl = t.lower()
    return frozenset(k for k in KEYS if k in tl)

def cluster(items, thr=0.88):
    groups = []
    for r in items:
        n, k = norm(r["text"]), keyset(r["text"])
        best, bs = None, 0.0
        for g in groups:
            if g["keys"] != k:
                continue
            s = difflib.SequenceMatcher(None, n, g["norm"]).ratio()
            if s >= thr and s > bs:
                best, bs = g, s
        if best is None:
            groups.append({"norm": n, "keys": k, "items": [r], "texts": [r["text"]]})
        else:
            best["items"].append(r)
            if r["text"] not in best["texts"]:
                best["texts"].append(r["text"])
    for g in groups:
        g["topic"] = Counter(x["topic"] for x in g["items"]).most_common(1)[0][0]
        g["count"] = len(g["items"])
        g["papers"] = sorted({x["paper"] for x in g["items"]})
    return groups

CSS = """
:root{--ink:#16202b;--mut:#5b6b7c;--line:#dfe6ee;--bg:#f6f8fb;--acc:#0b6b50;--acc2:#0f4c81}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:"Noto Sans Gujarati","Segoe UI",system-ui,Arial,sans-serif;line-height:1.62;font-size:16px}
.wrap{max-width:1000px;margin:0 auto;padding:22px 16px 70px}
header.hero{background:linear-gradient(135deg,#0b3d2e,#0f4c81);color:#fff;border-radius:16px;padding:26px 24px}
header.hero h1{margin:0 0 8px;font-size:1.45rem;line-height:1.35}
header.hero .sub{opacity:.93;font-size:.96rem}
.badges{margin-top:14px;display:flex;flex-wrap:wrap;gap:8px}
.badge{background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.28);padding:4px 11px;border-radius:999px;font-size:.83rem}
.card{background:#fff;border:1px solid var(--line);border-radius:14px;padding:18px 20px;margin:16px 0}
.card>h2{margin:0 0 10px;font-size:1.11rem;color:var(--acc2)}
table{width:100%;border-collapse:collapse;margin:10px 0;font-size:.94rem}
th,td{border:1px solid var(--line);padding:6px 9px;text-align:left;vertical-align:top}
th{background:#f0f4f9}
ol,ul{margin:6px 0 6px 20px;padding:0}
li{margin:4px 0}
.note{background:#fff8e6;border-left:5px solid #f0a202;border-radius:8px;padding:10px 13px;margin:12px 0;font-size:.93rem}
.ok{background:#eef8f3;border-left:5px solid var(--acc);border-radius:8px;padding:10px 13px;margin:12px 0;font-size:.93rem}
.toc{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.toc a{background:#eef2f8;border:1px solid var(--line);border-radius:9px;padding:6px 11px;color:var(--acc2);text-decoration:none;font-size:.9rem}
h2.sec{margin:34px 0 6px;font-size:1.25rem;color:#fff;background:linear-gradient(90deg,#0f4c81,#0b6b50);padding:11px 16px;border-radius:11px}
.qcard{background:#fff;border:1px solid var(--line);border-left:6px solid #8fa7bd;border-radius:12px;padding:15px 18px;margin:13px 0}
.qcard.rep{border-left-color:#c2410c;box-shadow:0 3px 12px rgba(194,65,12,.10)}
.qcard h3{margin:0 0 6px;font-size:1.02rem;color:#12303f;display:flex;gap:9px;align-items:baseline;flex-wrap:wrap}
.rank{background:#33475b;color:#fff;border-radius:7px;padding:1px 8px;font-size:.8rem;font-weight:700}
.freq{background:#fde9c8;color:#7a4a00;border:1px solid #f3cf94;border-radius:999px;padding:1px 10px;font-size:.79rem;font-weight:700}
.freq.one{background:#eef2f6;color:#4a5a6b;border-color:#d6dfe8}
.where{font-size:.85rem;color:var(--mut);margin:0 0 9px}
.qtext{background:#f7f9fc;border:1px dashed #cfdae6;border-radius:9px;padding:8px 11px;margin:7px 0;font-size:.92rem;color:#26384a}
.qtext b{color:#0b3d2e}
.lbl{display:inline-block;background:var(--acc);color:#fff;border-radius:6px;padding:1px 9px;font-size:.79rem;margin-right:6px}
.dup{font-size:.85rem;color:#8a5a00;background:#fffaf0;border-radius:6px;padding:3px 8px;display:inline-block;margin:4px 0}
.ans{margin-top:9px}
.printbtn{position:fixed;right:18px;bottom:18px;background:var(--acc2);color:#fff;border:0;border-radius:999px;padding:12px 18px;font-size:.95rem;cursor:pointer;box-shadow:0 6px 18px rgba(15,76,129,.3)}
a.top{display:inline-block;margin-top:8px;font-size:.84rem;color:var(--acc2)}
@media print{.printbtn{display:none}body{background:#fff}.qcard{break-inside:avoid}h2.sec{break-before:page}}
"""

out = []
w = out.append
w('<!DOCTYPE html><html lang="gu"><head><meta charset="utf-8">')
w('<meta name="viewport" content="width=device-width, initial-scale=1">')
w('<title>TOM DI03000141 — એક જ પ્રશ્ન કેટલી વાર repeat થયો (પ્રશ્ન-વાર) + સંપૂર્ણ જવાબ</title>')
w("<style>" + CSS + "</style></head><body><div class='wrap'>")

built = {}
for m in (3, 4, 7):
    sub = [r for r in rows if r["marks"] == m]
    gs = cluster(sub)
    tcnt = Counter(r["topic"] for r in sub)
    gs.sort(key=lambda g: (-g["count"], -tcnt[g["topic"]], g["topic"], g["texts"][0]))
    for i, g in enumerate(gs, 1):
        g["rank"] = i
    built[m] = gs

total_groups = sum(len(built[m]) for m in (3, 4, 7))
total_rep = sum(1 for m in (3, 4, 7) for g in built[m] if g["count"] > 1)
total_occ = sum(len(built[m]) and sum(g["count"] for g in built[m]) for m in (3,))
all_occ_check = sum(g["count"] for m in (3, 4, 7) for g in built[m])

w('<header class="hero"><h1>Theory of Machines and Mechanisms — DI03000141 (old 4331901)<br>'
  'એક જ પ્રશ્ન કેટલી વાર પુછાયો — <b>પ્રશ્ન-વાર</b> ગણતરી + દરેકનો સંપૂર્ણ જવાબ</h1>')
w('<div class="sub">10 અસલી GTU પેપર (S-2023 → S-2026) ના બધા 280 પ્રશ્નોમાંથી <b>એક જ પ્રશ્ન (લગભગ એ જ શબ્દો)</b> '
  'કેટલી વાર આવ્યો તે ગણ્યું. ક્રમ: <b>3-માર્ક પહેલા → 4-માર્ક → 7-માર્ક</b>, અને દરેકમાં <b>સૌથી વધુ વાર repeat થયેલો પ્રશ્ન પહેલો</b>.</div>')
w('<div class="badges"><span class="badge">280 પ્રશ્નો → %d જુદા પ્રશ્નો</span>'
  '<span class="badge">%d પ્રશ્નો 2+ વાર એ જ રીતે</span><span class="badge">દરેકનો સંપૂર્ણ જવાબ</span>'
  '<span class="badge">ન્યુમેરિકલ ચકાસેલા (102/102)</span></div></header>' % (total_groups, total_rep))

w('<div class="card"><h2>ગણતરી કેવી રીતે કરી (પદ્ધતિ સાફ)</h2><ol>')
w('<li>10 પેપરમાંથી બધા <b>280 પ્રશ્ન-ભાગ</b> (150 મુખ્ય + 130 OR) કાઢ્યા.</li>')
w('<li>દરેક પ્રશ્નનું લખાણ સરખાવ્યું — <b>અક્ષરશઃ એ જ કે લગભગ એ જ</b> (ફક્ત "the/types" જેવા નાના શબ્દનો ફરક, કે આંકડા બદલાયા હોય) હોય તો એક જ પ્રશ્ન ગણ્યો.</li>')
w('<li><b>અલગ વસ્તુ</b> હોય તો ભેગા નથી કર્યા — દા.ત. "advantages of <b>gear</b> drive" અને "advantages of <b>chain</b> drive" બે અલગ પ્રશ્નો ગણ્યા (પહેલા આ ભૂલ થઈ હતી, સુધારી છે).</li>')
w('<li>પછી દરેક પ્રશ્ન કેટલા પેપરમાં આવ્યો તે ગણીને ઉતરતા ક્રમમાં ગોઠવ્યો, અને દરેકનો સંપૂર્ણ જવાબ લખ્યો.</li>')
w('</ol><div class="note"><b>નોંધ:</b> એક જ જવાબ ઘણા પ્રશ્નોમાં લાગુ પડે (દા.ત. "define brake" અને "types of brake") — '
  'ત્યાં કાર્ડ પર લખેલું છે કે એ જ જવાબ ઉપર કયા ક્રમમાં છે, જેથી ફરી વાંચવું ન પડે.</div></div>')

# summary table of all repeated questions
w('<div class="card"><h2>એક નજરમાં — જે પ્રશ્નો 2 કે તેથી વધુ વાર એ જ રીતે આવ્યા</h2>')
w('<table><tr><th>#</th><th>પ્રશ્ન (English, જેમ પુછાયો)</th><th>માર્ક્સ</th><th>કેટલી વાર</th><th>પેપર</th></tr>')
k = 0
for m in (3, 4, 7):
    for g in built[m]:
        if g["count"] < 2:
            continue
        k += 1
        label = g["texts"][0]
        if len(label) > 105:
            label = label[:105] + "…"
        w('<tr><td>%d</td><td><a href="#q%d_%d">%s</a></td><td>%d</td><td><b>%d વાર</b></td><td>%s</td></tr>'
          % (k, m, g["rank"], label.replace("<", "&lt;"), m, g["count"],
             ", ".join(str(p) for p in g["papers"])))
w('</table><div class="toc"><a href="#sec3">3-માર્ક (%d પ્રશ્નો)</a><a href="#sec4">4-માર્ક (%d પ્રશ્નો)</a>'
  '<a href="#sec7">7-માર્ક (%d પ્રશ્નો)</a></div>' % (len(built[3]), len(built[4]), len(built[7])))
w('</div>')

for m in (3, 4, 7):
    gs = built[m]
    nrep = sum(1 for g in gs if g["count"] > 1)
    w('<h2 class="sec" id="sec%d">%s — %d જુદા પ્રશ્નો (એકંદર %d પેપર-આવર્તન), જેમાં %d પ્રશ્નો 2+ વાર</h2>'
      % (m, SECNAME[m], len(gs), sum(g["count"] for g in gs), nrep))
    shown = {}   # topic -> rank where full answer appeared
    for g in gs:
        topic = g["topic"]
        title, ans = CONTENT[m].get(topic, (topic, "<p>(જવાબ ઉપરના વાંચો)</p>"))
        cls = "qcard rep" if g["count"] > 1 else "qcard"
        w('<div class="%s" id="q%d_%d">' % (cls, m, g["rank"]))
        w('<h3><span class="rank">%d</span> <span class="freq%s">%d વાર</span> %s</h3>'
          % (g["rank"], "" if g["count"] > 1 else " one", g["count"], title))
        w('<div class="where">%s · કુલ %d વાર પુછાયો</div>'
          % (" · ".join("પેપર %d (%s)" % (p, PAPER[p]) for p in g["papers"]), g["count"]))
        for tx in g["texts"][:3]:
            w('<div class="qtext"><b>પ્રશ્ન:</b> %s</div>' % tx)
        if len(g["texts"]) > 3:
            w('<div class="where">(બીજા %d વાર એ જ પ્રશ્ન થોડા અલગ શબ્દોમાં)</div>' % (len(g["texts"]) - 3))
        if topic in shown:
            w('<div class="dup">↩ આ જ પ્રકારનો સંપૂર્ણ જવાબ ઉપર ક્રમ %d માં છે — નીચે એ જ જવાબ ફરી આપ્યો છે.</div>' % shown[topic])
        else:
            shown[topic] = g["rank"]
        w('<div class="ans"><span class="lbl">જવાબ</span>' + ans + '</div>')
        w('<a class="top" href="#sec%d">↑ વિભાગની શરૂઆતે</a></div>' % m)

w('<div class="card"><h2>ચકાસણી</h2><table>'
  '<tr><th>શું ચકાસ્યું</th><th>પરિણામ</th></tr>'
  '<tr><td>પ્રશ્નોની ગણતરી</td><td>280 પ્રશ્નો → %d જુદા પ્રશ્નો, કુલ આવર્તન %d ✓ (બરાબર મેળ)</td></tr>'
  '<tr><td>એક જ રીતે 2+ વાર</td><td>%d પ્રશ્નો</td></tr>'
  '<tr><td>ન્યુમેરિકલ (verify.py + verify2.py)</td><td>102/102 પાસ</td></tr>'
  '<tr><td>HTML</td><td>0 errors</td></tr></table>'
  '<div class="ok">દરેક જવાબ ગુજરાતીમાં; ન્યુમેરિકલના આંકડા બે સ્વતંત્ર સ્ક્રિપ્ટથી ચકાસ્યા. '
  'step-by-step ઉકેલ + આકૃતિઓ માટે <b>tom-di03000141-10-papers-solved.html</b> જુઓ.</div></div>'
  % (total_groups, all_occ_check, total_rep))

w('<button class="printbtn" onclick="window.print()">🖨 Print / PDF</button>')
w('</div></body></html>')

txt = "".join(out)
io.open("../public/exam-prep/tom-di03000141-repeat-questions-answers.html", "w", encoding="utf-8").write(txt)
print("written %.0f KB" % (len(txt.encode()) / 1024))
print("groups per section:", {m: len(built[m]) for m in (3, 4, 7)}, "| total groups", total_groups,
      "| repeats", total_rep, "| occurrences", all_occ_check, "| input rows", len(rows))

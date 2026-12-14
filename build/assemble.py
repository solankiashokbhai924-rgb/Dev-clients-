import io, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_figs
FIGS = build_figs.FIGS

parts = ["head.html"] + [f"p{i}.html" for i in range(1, 11)]
html = "\n".join(io.open(p, encoding="utf-8").read() for p in parts)

used = set()
def rep(m):
    name = m.group(1)
    if name not in FIGS:
        print("MISSING FIG:", name); used.add("!!"+name); return "<!-- missing -->"
    used.add(name)
    return FIGS[name]

html = re.sub(r"\{\{FIG:([a-zA-Z0-9_]+)\}\}", rep, html)

footer = """
<footer>
  <p>DI03000141 / 4331901 — Theory of Machines and Mechanisms · GTU Diploma Sem-3 Mechanical<br>
  10 past papers (2022–2026) · બધા પ્રશ્નોના ઉકેલ, ગુજરાતીમાં, આકૃતિઓ સાથે · તૈયાર કરેલું ગણતરી-ચકાસાયેલા જવાબો સાથે</p>
  <p><a href="tom-di03000141-solved-papers.html">→ બીજું ડોક્યુમેન્ટ: 10 GTU-pattern પેપર્સ + ફોર્મ્યુલા શીટ + પેપર એનાલિસિસ</a></p>
  <p><a href="#p1">↑ ઉપર જાઓ</a></p>
</footer>
<a class="top" href="#p1">↑ ઉપર</a>
<button class="printbtn" onclick="window.print()">🖨 Print / PDF</button>
</div>
</body>
</html>
"""
html = html + footer
out = "/home/user/Dev-clients-/public/exam-prep/tom-di03000141-10-papers-solved.html"
io.open(out, "w", encoding="utf-8").write(html)
print("written", out, len(html), "bytes")
missing = [u for u in used if u.startswith("!!")]
print("missing:", missing)
print("figures used:", len([u for u in used if not u.startswith('!!')]))
unused = sorted(set(FIGS) - used)
print("unused figures:", unused)

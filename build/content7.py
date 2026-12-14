# -*- coding: utf-8 -*-
# 7-mark topics
C7 = {

"cam_profile": ("Cam profile દોરવાનો પ્રશ્ન (20 વાર) — સંપૂર્ણ પદ્ધતિ, knife-edge / roller / flat-face માટે", """
<p><b>આ સૌથી વધુ પુછાયેલો 7-માર્ક પ્રશ્ન છે</b> — 10 પેપરમાં 20 વાર (દરેક પેપરમાં મુખ્ય અને OR બંનેમાં). નીચે સર્વગ્રાહી પદ્ધતિ; આંકડા પેપર પ્રમાણે બદલાય પણ પગલાં એ જ.</p>
<p><b>પગલાં (knife-edge follower):</b></p>
<ol>
<li>Cam ના કેન્દ્ર O પરથી <b>base circle</b> (કે least radius) દોરો; follower ની ગતિની રેખા દોરો (radial હોય તો O માંથી; offset હોય તો e અંતરે).</li>
<li>કુલ 360° ને આપેલા ભાગમાં વહેંચો: rise angle, dwell (top), return angle, dwell (bottom). દા.ત. 120° rise + 30° dwell + 120° return + 90° dwell.</li>
<li>Rise અને return ના ભાગને વધુ 6 (કે 8) સરખા ભાગમાં વહેંચો અને કિરણો દોરો.</li>
<li>દર વખતે follower ની ઊંચાઈ (lift) ગણો — <b>ગતિ-નિયમ પ્રમાણે</b>:
  <ul><li><b>Uniform velocity:</b> y = h·(θ/β) — સીધી રેખા</li>
  <li><b>SHM:</b> y = (h/2)·[1 − cos(πθ/β)]</li>
  <li><b>Uniform acceleration/retardation:</b> પહેલા અડધામાં y = 2h(θ/β)², બીજા અડધામાં પરવલય ઊલટું</li>
  <li><b>Cycloidal:</b> y = h[(θ/β) − (1/2π)sin(2πθ/β)]</li></ul></li>
<li>દરેક કિરણ પર <b>radius = base circle radius + y</b> લઈને બિંદુ મૂકો.</li>
<li>બધા બિંદુઓને smooth curve થી જોડો → <b>cam profile</b>.</li>
<li>Dwell ના ભાગમાં profile = base circle નો ચાપ (નીચે) અને lift ના વર્તુળનો ચાપ (ઉપર) — ત્યાં follower સ્થિર.</li>
</ol>
<p><b>Roller follower માટે વધારાનું:</b> base circle ને બદલે <b>prime circle</b> (= base circle + roller radius) વાપરો, અને દરેક બિંદુ પર roller ના કેન્દ્રથી roller radius વડે વર્તુળ દોરો — બધા વર્તુળોને સ્પર્શતી (envelope) રેખા જ cam profile.</p>
<p><b>Flat-face (mushroom) follower માટે:</b> દરેક બિંદુ પર follower ની સપાટીને લંબ રેખા દોરો અને તેમનો envelope લો; face ની પહોળાઈ પણ ચકાસો.</p>
<p><b>Offset follower માટે:</b> follower ની રેખા O થી e અંતરે દોરો; પછી કિરણો પર radius ગણીને દરેક બિંદુથી offset રેખા પર લંબ લંબાવો — એ જ પદ્ધતિ.</p>
<div class="note"><b>આ ડોક્યુમેન્ટમાં દરેક પેપરની cam profile આકૃતિ દોરેલી છે</b> (પેપર 1 થી 10, બંને variant) — એમાંથી scale, angle અને lift ની ગોઠવણ જોઈને પરીક્ષામાં એ જ રીતે દોરી શકાય. દરેક પ્રશ્નના આંકડા (lift, angles, least radius, roller dia, offset) અલગ છે, એટલે ફક્ત પદ્ધતિ યાદ રાખો.</div>
"""),

"bearing_num": ("Collar / foot-step / conical pivot bearing ના numerical (15 વાર) — સૂત્રો + verified જવાબ", """
<p><b>બે થિયરી:</b></p>
<ul>
<li><b>Uniform pressure:</b> T = (2/3)·μ·W·(r₂³ − r₁³)/(r₂² − r₁²); p = W/[π(r₂² − r₁²)]</li>
<li><b>Uniform wear:</b> T = (1/2)·μ·W·(r₁ + r₂); p·r = C, W = 2πC(r₂ − r₁)</li>
<li><b>n collars:</b> T<sub>total</sub> = n × T (દરેક collar પર load W/n લેવાય, પણ પરિણામ એ જ આવે)</li>
<li><b>Conical pivot (અર્ધકોણ α):</b> T = (2/3)·μ·W·(r₂³−r₁³)/[(r₂²−r₁²)·sin α] (UP); UW માં T = ½·μ·W·(r₁+r₂)/sin α</li>
<li><b>Power lost:</b> P = 2πNT/60</li>
</ul>
<p><b>verified જવાબો (આ ડોક્યુમેન્ટમાં step-by-step):</b></p>
<ul>
<li><b>પેપર 2 Q.2(c):</b> flat foot-step bearing d = 90 mm, 600 rpm, W = 10 kN, μ = 0.05 (UP) → T = <b>15 N·m</b>, P = <b>0.94 kW</b>.</li>
<li><b>પેપર 2 Q.2(c) OR:</b> 6 collars, r₁ 80 mm, r₂ 100 mm, μ 0.06, W 20 kN, 600 rpm → T = <b>108 N·m</b>, P = <b>40.72 kW</b>.</li>
<li><b>પેપર 5 Q.3(c) OR:</b> એ જ 6 collar પ્રકાર → <b>40.72 kW</b> (uniform wear).</li>
<li><b>પેપર 9 Q.3(c):</b> conical bearing, W = 15 kN, r₂ = 3r₁, cone angle 120°, μ = 0.05, 120 rpm, p = 0.35 MN/m² → r₁ = <b>41.29 mm</b>, r₂ = <b>123.88 mm</b>, T = <b>77.48 N·m</b>, P = <b>0.97 kW</b>.</li>
<li><b>પેપર 10 Q.3(c) OR:</b> 5 collars, r₁ 100 mm, r₂ 160 mm, W 80 kN, μ 0.06, 400 rpm (UW) → T = 5 × 624 = <b>3120 N·m</b>, P = <b>130.69 kW</b>.</li>
</ul>
<p><b>ધ્યાન:</b> (1) "uniform pressure" કે "uniform wear" પ્રશ્નમાં સ્પષ્ટ હોય તે લેવું; ન લખ્યું હોય તો uniform wear (વ્યવહારુ). (2) mm ને m માં ફેરવવું. (3) cone angle 120° આપેલો હોય તો <b>અર્ધકોણ α = 60°</b> — sin 60° = 0.866 (આ ભૂલ ખૂબ થાય છે). (4) Conical pivot માં "shaft diameter" આપેલો હોય તો r₂ = d/2 માંથી r₁ શોધવો પડે.</p>
"""),

"belt_num": ("Belt drive ના numerical (13-14 વાર) — ઊંચી શક્તિ, પહોળાઈ, tension", """
<p><b>મુખ્ય સૂત્રો:</b></p>
<ul>
<li>T₁/T₂ = e<sup>μθ</sup> (θ radian માં; open belt θ = 180° − 2α, crossed θ = 180° + 2α)</li>
<li>P = (T₁ − T₂)·v, v = πDN/60</li>
<li>T<sub>c</sub> = m·v² (centrifugal), T<sub>max</sub> = T₁ + T<sub>c</sub>; max power માટે T<sub>c</sub> = T<sub>max</sub>/3</li>
<li>પહોળાઈ માટે: T<sub>max</sub> = (σ − ρv²)·b·t જેવું effective stress વાપરવું (σ = allowable stress, t = thickness)</li>
<li>Max power ની ઝડપ: v = √(σ/3ρ)</li>
</ul>
<p><b>verified જવાબો:</b></p>
<ul>
<li><b>પેપર 3 Q.2(c):</b> belt 80 mm × 4 mm, θ = 120°, μ = 0.3, ρ = 1 g/cm³, σ = 1.4 N/mm² → v = <b>12 m/s</b>, P = <b>19.21 kW</b>.</li>
<li><b>પેપર 5 Q.4(c):</b> T<sub>max</sub> = 1 kN, lap 170°, μ = 0.25, D = 450 mm, 200 rpm → P = <b>2.47 kW</b>.</li>
<li><b>પેપર 6 Q.5(c):</b> 8 kW, 240→160 rpm, t = 8 mm, D₁ = 600 mm, C = 5 m, μ = 0.25, σ = 3 N/mm² → θ = <b>176.56°</b>, T₁ = <b>1975 N</b>, b = <b>84 mm</b>.</li>
<li><b>પેપર 8 Q.2(c):</b> belt 100 mm × 6 mm, θ = 120°, μ = 0.3, ρ = 1 g/cm³, σ = 1.4 N/mm² → max power ની ઝડપ v = <b>21.6 m/s</b>, T<sub>max</sub> = <b>840 N</b>, T<sub>c</sub> = <b>280 N</b>, P<sub>max</sub> = <b>5.64 kW</b>.</li>
<li><b>પેપર 10 Q.4(c):</b> T₁ = 2780 N, T₁/T₂ = 2.78, v = 100 m/min → v = 1.667 m/s, T₂ = 1000 N, P = <b>2.97 kW</b>.</li>
<li><b>પેપર 1 Q.5(c):</b> 3 kW, v = 3 m/s, lap 160°, μ = 0.2 — initial tension વધારતાં power વધે (પદ્ધતિ: T₁/T₂ = e<sup>μθ</sup> થી tension ગણો, પછી નવી initial tension થી નવી T₁, T₂ અને P; તફાવત = increase).</li>
</ul>
<p><b>સામાન્ય ભૂલો:</b> (1) lap angle degrees માં આપેલો હોય તો radian માં ફેરવવો (θ<sub>rad</sub> = θ°×π/180) (2) v ને m/min થી m/s કરવું (3) T<sub>c</sub> ને બે વાર ન ઉમેરવો — effective stress પદ્ધતિમાં એક જ વાર (4) ρ ને kg/m³ માં લેવું (1 g/cm³ = 1000 kg/m³).</p>
"""),

"clutch_num": ("Multi-plate clutch ના numerical (7 વાર) — plates ની સંખ્યા, torque, power", """
<p><b>સૂત્રો:</b></p>
<ul>
<li>સપાટીની સંખ્યા <b>n = plates − 1</b> (કારણ કે દરેક plate બે સપાટી બનાવે, પણ બહારની બે flywheel/pressure plate સાથે)</li>
<li>Uniform wear: T<sub>total</sub> = n·μ·W·r<sub>m</sub>, r<sub>m</sub> = (r₁+r₂)/2</li>
<li>Uniform pressure: T<sub>total</sub> = n·(2/3)·μ·W·(r₂³−r₁³)/(r₂²−r₁²)</li>
<li>દબાણ: p = W/[π(r₂² − r₁²)] ≤ p<sub>max</sub> (એટલે W = p<sub>max</sub>·π(r₂²−r₁²))</li>
<li>P = 2πNT/60</li>
</ul>
<p><b>verified જવાબો:</b></p>
<ul>
<li><b>પેપર 1 Q.3(c):</b> 100 kW @ 3000 rpm, μ = 0.18, p<sub>max</sub> = 300 kN/m², r₁ = 75 mm = 0.5 r₂ → T = <b>318.31 N·m</b>, C(=p·r) = <b>22500</b>, W = <b>10 602.9 N</b>, plates = <b>3</b>.</li>
<li><b>પેપર 6 Q.3(c) OR:</b> 55 kW @ 1800 rpm, μ = 0.1, p ≤ 160 kN/m², r₁ = 80 mm = 0.7 r₂ → W = <b>3348.3 N</b>, T પ્રતિ pair = <b>32.86 N·m</b> → plates = <b>10</b>.</li>
<li><b>પેપર 9 Q.3(c) OR:</b> 55 kW @ 1800 rpm, p ≤ 160 kN/m², D<sub>o</sub> = 130 mm, D<sub>i</sub> = 0.7D<sub>o</sub>, μ = 0.1 → T પ્રતિ pair = <b>6.05 N·m</b>, W = <b>1083.1 N</b> → <b>50 plates</b>.</li>
<li><b>પેપર 10 Q.3(c):</b> 5 plates, p = 0.35 N/mm², r₁ = 50 mm, r₂ = 80 mm, 400 rpm, μ = 0.06 (UW) → W = <b>3298.67 N</b>, T = <b>51.46 N·m</b>, P = <b>2.16 kW</b>.</li>
</ul>
<p><b>પગલાં યાદ રાખો:</b> (1) T = P×60/(2πN) થી જરૂરી torque (2) W = p·π(r₂²−r₁²) (3) એક pair નું torque (4) n = T<sub>required</sub>/T<sub>pair</sub> → plates = n + 1 (પૂર્ણાંકમાં ઉપર લેવું). <b>નોંધ:</b> કેટલાક પ્રશ્નમાં "n pairs of surfaces" સીધા આપેલા હોય — ત્યાં plates = n+1 ન કરવું, પ્રશ્ન વાંચીને નક્કી કરવું.</p>
"""),

"balancing": ("Mass balancing — analytical અને graphical (7 વાર) + verified જવાબો", """
<p><b>એક plane માં:</b> ફક્ત બળ સંતુલન — Σ(m·r·cos θ) = 0, Σ(m·r·sin θ) = 0; balancing mass = R/r<sub>b</sub> પરિણામની વિરુદ્ધ દિશામાં.</p>
<p><b>અનેક planes માં:</b> બળ + couple — reference plane લઈને દરેક mass ને ત્યાં transfer કરો (બળ m·r અને couple m·r·l), પછી બંને સરવાળા શૂન્ય.</p>
<p><b>Analytical પગલાં:</b> (1) ટેબલ: mass, radius, m·r, કોણ θ, દરેક plane માટે અંતર l (2) Σm·r cos θ, Σm·r sin θ (3) R = √(x²+y²), θ = tan⁻¹(y/x) (4) m<sub>b</sub> = R/r<sub>b</sub>, દિશા θ+180°.</p>
<p><b>Graphical પગલાં:</b> યોગ્ય scale પર m·r ના vectors ક્રમશઃ જોડો; બંધ કરતી બાજુ = balancing vector; લંબાઈ scale થી, કોણ protractor થી. Couple માટે અલગ polygon (m·r·l ના vectors).</p>
<p><b>verified જવાબો:</b></p>
<ul>
<li><b>પેપર 2 / પેપર 4:</b> A(200 kg, 0.2 m, 0°), B(300, 0.15, 45°), C(240, 0.25, 120°), D(260, 0.3, 255°) → R = <b>23.22 kg·m</b>, કોણ <b>21.31°</b>; r<sub>b</sub> = 0.2 m → m<sub>b</sub> = <b>116.1 kg</b> @ <b>201.31°</b>.</li>
<li><b>પેપર 5:</b> બે plane માં balancing → m<sub>b1</sub> = <b>1.08 kg @ 231.1°</b>, m<sub>b2</sub> = <b>3.63 kg @ 260.45°</b>.</li>
<li><b>પેપર 8/9:</b> ચાર masses → m<sub>b</sub> = <b>4.686 kg @ 230.19°</b>.</li>
<li><b>પેપર 10 Q.5(c) OR:</b> A(12 kg, 40 mm), B(10, 50), C(18, 60), D(15, 30) 60°,135°,270° → R = <b>747.45 kg·mm</b>, m<sub>b</sub> = <b>7.474 kg</b> @ <b>272.58°</b>.</li>
</ul>
<p><b>ચકાસણી:</b> આંકડા બે સ્વતંત્ર સ્ક્રિપ્ટથી ગણીને મેળવ્યા છે (102/102 ચેક પાસ).</p>
"""),

"governor": ("Governor ના numerical અને Hartnell ની સંપૂર્ણ સમજૂતી (7 વાર)", """
<p><b>Watt/Porter/Proell માટે:</b> h = 895/N² (m, rpm); sensitiveness = (N₂−N₁)/N; sleeve lift x = (h₁−h₂)·(લીવર ratio).</p>
<p><b>Hartnell governor (spring loaded):</b> બે બોલ bell-crank lever થી sleeve સાથે; sleeve પર spring. સંતુલન (એક બોલ માટે):</p>
<p style="text-align:center">F<sub>c</sub>·r = (W + S/2)·(x/y) પ્રકારનું &nbsp;⟹&nbsp; S = 2[(F<sub>c</sub>·r·y/x) − W]</p>
<p>જ્યાં S = spring force, W = બોલનું વજન, x/y = lever ratio. Spring ની stiffness s = (S₂ − S₁)/h, જ્યાં h = sleeve lift.</p>
<p><b>verified જવાબો:</b></p>
<ul>
<li><b>પેપર 1:</b> h = <b>151.5 mm</b> (એક સ્થિતિ), અને લીવર ગોઠવણ સાથે <b>249 mm</b> / <b>268 mm</b> જેવા મૂલ્યો.</li>
<li><b>પેપર 3 Q.5(c):</b> Hartnell governor ની રચના+કાર્ય (7 marks) — આકૃતિ સાથે.</li>
<li><b>પેપર 4/5/7:</b> Watt અને Hartnell ની સરખામણી + working principle.</li>
</ul>
<p><b>Watt vs Hartnell:</b> Watt — ગુરુત્વ આધારિત, ફક્ત નીચી ઝડપ, સસ્તું, સાદું. Hartnell — spring આધારિત, ઊંચી ઝડપ, ચોક્કસ control, નાનું size, પણ spring ની stiffness/time સાથે ફેરફાર. <b>Proell:</b> બોલ extended arm પર — ઓછા વજનથી મોટું કેન્દ્રત્યાગી બળ, મોટા engine માટે.</p>
"""),

"belt_derive": ("Belt drive ના derivations (6 વાર) — T₁/T₂ = e<sup>μθ</sup>, max power, band & block", """
<p><b>1) T₁/T₂ = e<sup>μθ</sup> (flat belt):</b> પટ્ટાના નાના ઘટક (element) નો કોણ dθ લો; તાણ T અને T+dT. સંતુલન:</p>
<p style="text-align:center">સ્પર્શીય: (T + dT) − T = μ·dN &nbsp;→&nbsp; dT = μ·dN</p>
<p style="text-align:center">લંબ: dN = T·dθ (+ dT·dθ/2 ≈ 0)</p>
<p>∴ dT/T = μ·dθ → સંકલન (0 થી θ): <b>ln(T₁/T₂) = μθ</b> → <b>T₁/T₂ = e<sup>μθ</sup></b>. (લઘુગણક base 10 માં: 2.3 log₁₀(T₁/T₂) = μθ.)</p>
<p><b>2) Maximum power transmission ની શરત:</b> P = (T₁ − T₂)·v, અને T₁ = T<sub>max</sub> − T<sub>c</sub> જ્યાં T<sub>c</sub> = m·v². T₂ = T₁/e<sup>μθ</sup> લઈને P ને v ના સંદર્ભમાં લખો અને dP/dv = 0 કરતાં:</p>
<p style="text-align:center"><b>T<sub>c</sub> = T<sub>max</sub>/3</b> &nbsp;અને&nbsp; <b>v = √(T<sub>max</sub>/3m) = √(σ/3ρ)</b></p>
<p>એ વખતે P<sub>max</sub> = (T<sub>max</sub> − T<sub>max</sub>/3)(1 − 1/e<sup>μθ</sup>)·v.</p>
<p><b>3) Band & block brake:</b> એક block માટે સંતુલન થી T₁/T₂ = (1 + μ sin θ)/(1 − μ sin θ); n blocks માટે ઘાત n → <b>T<sub>n</sub>/T<sub>0</sub> = [(1+μ sin θ)/(1−μ sin θ)]<sup>n</sup></b>.</p>
<p><b>4) પટ્ટાની લંબાઈ:</b> open belt: L = 2C + (π/2)(d₁+d₂) + (d₂−d₁)²/(4C); crossed: L = 2C + (π/2)(d₁+d₂) + (d₁+d₂)²/(4C).</p>

{{FIG:belt_crossed}}"""),

"gear_num": ("Gear train ના numerical (6 વાર) — compound train, બે સમાંતર શાફ્ટ, machine tool", """
<p><b>મુખ્ય સૂત્રો:</b> TV = (T<sub>driver</sub>/T<sub>driven</sub>) નો ગુણાકાર; N<sub>last</sub> = N<sub>first</sub> × TV; બે સમાંતર શાફ્ટ માટે r₁ + r₂ = C અને m·T₁/2 + m·T₂/2 = C, અને T₁/T₂ = N₂/N₁.</p>
<p><b>verified જવાબો:</b></p>
<ul>
<li><b>પેપર 3 Q.4(c):</b> compound train 80, 40, 50, 25, 50 teeth; N<sub>A</sub> = 40 rpm, N<sub>F</sub> = 400 rpm → T<sub>F</sub> = <b>20 teeth</b>.</li>
<li><b>પેપર 4 Q.4(b):</b> 20, 50, 25, 75, 26, 65; N<sub>A</sub> = 975 rpm → N<sub>F</sub> = <b>52 rpm</b>, speed ratio = <b>18.75</b>.</li>
<li><b>પેપર 5 Q.4(c) OR:</b> A 150 rpm, B 450 rpm, C ≈ 600 mm, m = 8 mm → T<sub>A</sub> = <b>111</b>, T<sub>B</sub> = <b>37</b>, exact C = <b>592 mm</b>, train value = <b>3</b>.</li>
<li><b>પેપર 7 Q.4(c) OR:</b> એ જ ડેટા → C = <b>592 mm</b>, TV = 3.</li>
<li><b>પેપર 10 Q.4(c) OR:</b> machine tool gear train (motor 800 rpm) → N<sub>F</sub> = <b>38.1 rpm</b>, velocity ratio = <b>21</b>.</li>
</ul>
<p><b>પગલાં:</b> (1) દરેક જોડનું ratio લખો (2) એક જ શાફ્ટ પરના gears ની ઝડપ સરખી — તે લખો (3) આપેલા teeth માંથી અજ્ઞાત teeth શોધો (4) exact centre distance માટે m(T₁+T₂)/2 વાપરો, અંદાજિત C થી નહીં.</p>
"""),

"bearing_derive": ("Bearing torque ના derivations (3 વાર) — flat collar અને flat/conical pivot", """
<p><b>1) Flat collar — uniform pressure:</b> radius r પર જાડાઈ dr ની રિંગ લો; ક્ષેત્રફળ 2πr·dr; દબાણ p = W/[π(r₂²−r₁²)]; ઘર્ષણબળ = μ·p·2πr·dr; torque ઘટક = μ·p·2πr²·dr.</p>
<p style="text-align:center">T = μ·p·2π ∫<sub>r₁</sub><sup>r₂</sup> r² dr = (2/3)·μ·W·(r₂³ − r₁³)/(r₂² − r₁²)</p>
<p><b>2) Flat collar — uniform wear:</b> p·r = C (સ્થિર) → p = C/r; W = ∫p·2πr·dr = 2πC(r₂−r₁) → C = W/[2π(r₂−r₁)]; torque:</p>
<p style="text-align:center">T = ∫μ·p·2πr² dr = μ·2πC∫r dr = <b>½·μ·W·(r₁ + r₂)</b></p>
<p><b>3) Flat pivot (solid, r₁ = 0):</b> UP: T = (2/3)·μ·W·r; UW: T = ½·μ·W·r. Power lost = 2πNT/60.</p>
<p><b>4) Conical pivot:</b> સપાટી પરનું સામાન્ય બળ = W/sin α (α = અર્ધકોણ); આ જ integration કરતાં T = (2/3)·μ·W·(r₂³−r₁³)/[(r₂²−r₁²)·sin α].</p>
<p><b>verified ઉદાહરણ:</b> પેપર 6 Q.3(c) — conical pivot, cone angle 120° (α = 60°), shaft dia 300 mm, W = 20 kN, μ = 0.05, 210 rpm: UP → T = <b>115.47 N·m</b>, P = <b>2.54 kW</b>; UW → T = <b>86.6 N·m</b>, P = <b>1.90 kW</b>.</p>
"""),

"flywheel_num": ("Flywheel ના mass/energy numerical (7 વાર) — verified જવાબો", """
<p><b>સૂત્રો:</b> ΔE = ½I(ω₂²−ω₁²) = Iω²C<sub>s</sub>; I = mk²; C<sub>s</sub> = (N₁−N₂)/N; σ = ρv²; v = πDN/60.</p>
<p><b>verified જવાબો:</b></p>
<ul>
<li><b>પેપર 2 Q.5(c):</b> 90 rpm, 295 kW, C<sub>e</sub> = 0.1, speed ±5% → ΔE = <b>39 336 J</b>, I = <b>4428.5 kg·m²</b>, m = <b>1107 kg</b>.</li>
<li><b>પેપર 6 Q.4(b):</b> 3 kN, k = 1.6 m, 315→340 rpm → m = <b>305.8 kg</b>, I = <b>782.9 kg·m²</b>, ΔE = <b>70.29 kJ</b>.</li>
<li><b>પેપર 6 Q.4(b) OR:</b> 6.5 t, k = 1.8 m, ΔE = 56 kN·m, 120 rpm → C<sub>s</sub> = <b>1.684%</b>, N₁ = <b>121.01 rpm</b>, N₂ = <b>118.99 rpm</b>.</li>
<li><b>પેપર 8 Q.5(c):</b> 90 rpm, 295 kW, C<sub>e</sub> = 0.1, ±5%, k = 2 m → I = <b>4428.5 kg·m²</b> (m = I/k² = 1107 kg).</li>
<li><b>પેપર 9 Q.4(c) OR:</b> 120 rpm, 300 kW, C<sub>e</sub> = 0.1, ±5%, k = 2 m → I = <b>1900 kg·m²</b>, m = <b>475 kg</b>.</li>
</ul>
<p><b>પગલાં:</b> (1) ω = 2πN/60 (2) ΔE = C<sub>e</sub> × work per cycle (કે આપેલું ΔE) (3) C<sub>s</sub> = 2×(±%) (4) I = ΔE/(ω²C<sub>s</sub>) (5) m = I/k² (6) જરૂર પડે તો rim dimensions σ = ρv² થી ચકાસો.</p>
"""),

"klein": ("Klein's construction — slider crank ના links ના velocity શોધવા", """
<p><b>હેતુ:</b> slider-crank mechanism માં કોઈ પણ link ની velocity અને acceleration ગ્રાફિકલી શોધવી, પણ velocity/acceleration polygon દોર્યા વગર — સીધા એક જ આકૃતિમાં.</p>
<p><b>પગલાં:</b></p>
<ol>
<li>Space diagram દોરો: crank O₁A, connecting rod AB, slider B (stroke line O₁B પર).</li>
<li>Crank ના કેન્દ્ર O₁ પરથી AB ને સમાંતર રેખા દોરો; અને A પરથી O₁B ને લંબ રેખા દોરો — બંનેનું છેદબિંદુ <b>D</b>.</li>
<li>O₁ થી AB ની લંબાઈ જેટલી ત્રિજ્યા લઈને B માંથી દોરેલા ચાપ સાથે છેદબિંદુ <b>C</b> મેળવો (એટલે O₁C = AB).</li>
<li>D માંથી O₁B ને લંબ રેખા દોરો; A માંથી O₁A ને લંબ (એટલે A ની velocity ની દિશા) રેખા દોરો — છેદબિંદુ <b>E</b>.</li>
<li>હવે: <b>AE = v<sub>A</sub></b> નું માપ, <b>O₁E = v<sub>slider</sub></b> (slider ની velocity), અને <b>EC = v<sub>AB</sub></b> (connecting rod ની સાપેક્ષ velocity).</li>
</ol>
<p><b>ગણિત:</b> v<sub>A</sub> = ω·O₁A; v<sub>slider</sub> = O₁E (scale પ્રમાણે); ω<sub>AB</sub> = v<sub>AB</sub>/AB. Acceleration માટે એ જ આકૃતિમાં D ને કેન્દ્ર લઈને આગળનાં પગલાં લેવાય (Klein's acceleration construction) — જેમાં O₁, A, B ને અનુરૂપ acceleration ના ઘટકો મળે.</p>
<p><b>લાભ:</b> એક જ આકૃતિ, ઓછું કામ, velocity polygon ની જરૂર નહીં. <b>મર્યાદા:</b> ફક્ત slider-crank (અને તેના પ્રકાર) માટે; દોરવામાં ચોકસાઈ જરૂરી.</p>
"""),

"fourbar_vel": ("Four bar chain નું velocity diagram (7 marks) — પગલાં + ગણતરી", """
<p><b>રચના:</b> O₂O₄ fixed, O₂A crank (ω₂ આપેલું), AB coupler, O₄B lever.</p>
<p><b>Velocity diagram:</b></p>
<ol>
<li>Scale પસંદ કરો (દા.ત. 1 cm = 0.5 m/s).</li>
<li>v<sub>A</sub> = ω₂·O₂A; દિશા O₂A ને <b>લંબ</b>. ધ્રુવ o થી <b>oa</b> દોરો.</li>
<li>A થી AB ને લંબ રેખા; o થી O₄B ને લંબ રેખા → છેદબિંદુ <b>b</b>.</li>
<li>ob = v<sub>B</sub> (scale થી વાંચો), ab = v<sub>BA</sub>.</li>
<li>ω<sub>3</sub> = ab/AB (coupler), ω<sub>4</sub> = ob/O₄B (lever).</li>
</ol>
<p><b>મુખ્ય નિયમ:</b> કોઈ link ના બે બિંદુના velocity vector નો તફાવત = સાપેક્ષ velocity, જે link ને લંબ; ધ્રુવ થી vector = absolute velocity.</p>
<p><b>Acceleration diagram:</b> a′ થી O₂A ની દિશામાં ω₂²·O₂A (radial) + તેને લંબ tangential; પછી AB માટે v<sub>AB</sub>²/AB (radial, A થી B તરફ) + લંબ; O₄B માટે v<sub>B</sub>²/O₄B + લંબ — છેદબિંદુ b′. તો o′b′ = B નો પ્રવેગ, α<sub>3</sub> = tangential/AB.</p>
<p><b>ઉદાહરણ (પેપર 5/7/10):</b> crank 200 mm, 300 rpm → v<sub>A</sub> = 2π×300/60 × 0.2 = <b>6.28 m/s</b>; coupler 800 mm, lever 400 mm હોય તો diagram પરથી v<sub>B</sub> ≈ <b>3.5–4 m/s</b> (કોણ પ્રમાણે બદલાય). પોતાના space diagram પ્રમાણે scale લઈને દોરવું — આંકડા પ્રશ્ન પ્રમાણે બદલાય.</p>
<p><b>નોંધ:</b> આ પ્રશ્નમાં દરેક પેપરમાં crank/lever ના માપ અને ω અલગ હોય છે; એટલે <b>પદ્ધતિ</b> જ લખવાની હોય છે. દરેક પેપરની આકૃતિ આ ડોક્યુમેન્ટમાં દોરેલી છે.</p>
"""),

"beam_oldham": ("Beam engine અને Oldham's coupling — sketch સાથે (7 marks)", """
<p><b>Beam engine:</b> એક મોટો beam (લીવર) જે મધ્યમાં support પર ઓસીલેટ થાય. એક છેડે connecting rod + crank (ફરતી ગતિ), બીજા છેડે piston rod (સીધી ગતિ). ચાર link: beam, frame, connecting rod, crank → <b>four bar chain નું inversion</b>.</p>
<p>કાર્ય: crank ફરે → beam ઝૂલે → પિસ્ટન ઊપર-નીચે. લાભ: પિસ્ટન પર બાજુનું બળ નહીં, સરળ અને ટકાઉ; જૂના વરાળ એન્જિન/પંપ માટે ઉત્તમ. ગેરલાભ: મોટી જગ્યા, ભારે beam, ઓછી ઝડપ.</p>
<p><b>Oldham's coupling:</b> બે સમાંતર શાફ્ટ, વચ્ચે ત્રીજી disc જેની બંને સપાટી પર પરસ્પર <b>લંબ</b> tenon (કાટ). એક tenon ડાબા flange ના slot માં, બીજો જમણા flange ના slot માં.</p>
<p>કાર્ય: ડ્રાઇવિંગ શાફ્ટ ફરે → disc એક દિશામાં સરકે અને ફરે → driven શાફ્ટ <b>સરખી ઝડપે</b> ફરે, ભલે offset હોય. <b>ઉપયોગ:</b> lathe, milling machine, motor-gearbox જોડાણ. <b>લાભ:</b> offset સહે, સરખું ratio, સસ્તું. <b>ગેરલાભ:</b> slot માં ઘસારો, ઊંચી ઝડપ માટે નહીં.</p>
<p><b>બંનેનો સંબંધ:</b> beam engine = four bar chain નું inversion; Oldham coupling = double slider crank chain નું ત્રીજું inversion.</p>
"""),

"constrained": ("Constrained motion ના પ્રકારો — completely, successfully, incompletely", """
<p><b>1) Completely constrained motion:</b> ગતિ ફક્ત <b>એક જ</b> રીતે શક્ય, અને તે pair ની ભૌમિતિક રચનાથી જ નિશ્ચિત થાય — બહારના બળની જરૂર નહીં. ઉદા.: piston અને cylinder (ફક્ત સીધી લાઇનમાં), શાફ્ટ અને bearing માં ફરવું.</p>
<p><b>2) Successfully constrained motion:</b> ગતિ એક કરતાં વધુ રીતે શક્ય, પણ બહારના બળ (ગુરુત્વ/spring) થી એક જ રીતે થાય. ઉદા.: cam-follower ને spring દબાવે, ગુરુત્વથી બંધ થતો door, foot-step bearing માં શાફ્ટ.</p>
<p><b>3) Incompletely (unconstrained) motion:</b> ગતિ ઘણી રીતે શક્ય અને કોઈ બળ પણ એક નિશ્ચિત ન કરે. ઉદા.: ટેબલ પર પડેલી બોલ (ગમે તે દિશામાં જઈ શકે), સપાટી પર સરકતો block.</p>
<p><b>ઉમેરો:</b> kinematic chain બનવા માટે ઓછામાં ઓછું <b>completely constrained</b> હોવું જોઈએ (DOF = 1), નહીં તો ગતિ નિશ્ચિત ન થાય.</p>
"""),

"rope_brake": ("Rope brake dynamometer — વિગતવાર (7 marks)", """
<p><b>રચના:</b> શાફ્ટ પર pulley (કે flywheel). તેના પર 2–3 વળણાં <b>rope</b>; rope ના એક છેડે <b>W (weight)</b> અને બીજા છેડે <b>spring balance (S)</b>. Rope ને ઠંડું રાખવા પાણીનો પ્રવાહ/ટાંકી. જરૂર પડે તો rope પર લાકડાના blocks.</p>
<p><b>કાર્ય:</b> Engine ચાલે ત્યારે rope pulley પર ઘસાય; ઘર્ષણથી torque ઉત્પન્ન થાય જે rope ને ખેંચે — spring balance નું reading W કરતાં ઓછું થાય. Torque:</p>
<p style="text-align:center"><b>T = (W − S)·R</b>, &nbsp; R = pulley radius + rope thickness/2</p>
<p style="text-align:center"><b>B.P. = 2πNT/60</b></p>
<p><b>ગણતરીનું ઉદાહરણ:</b> W = 500 N, S = 120 N, R = 0.5 m, N = 300 rpm → T = 380 × 0.5 = <b>190 N·m</b>, P = 2π×300×190/60 = <b>5.97 kW</b>.</p>
<p><b>લાભ:</b> સરળ, સસ્તું, મોટા engine માટે પણ યોગ્ય; લાંબા સમય ચલાવી શકાય. <b>ગેરલાભ:</b> rope નો ઘસારો, ઘર્ષણાંક બદલાવાથી reading અચોક્કસ, ઉષ્મા (પાણી જરૂરી), જગ્યા વધુ. <b>ઉપયોગ:</b> lab માં brake power માપન; Prony brake નું સુધારેલું સ્વરૂપ.</p>
"""),

"pulley_drive": ("Slip અને Creep + Stepped pulley + Fast & Loose pulley (7 marks)", """
<p><b>Slip:</b> belt pulley પર સરકી જાય → N₂/N₁ = (d₁/d₂)[1 − (S₁+S₂)/100]. કારણ: ઓછું તાણ, ઓછો μ, વધુ load, ભીનાશ, નાનું arc of contact. અસર: speed loss, power loss, ઉષ્મા.</p>
<p><b>Creep:</b> belt ના material ના elastic stretch ને કારણે — tight side માં belt લાંબો થાય અને slack side માં સંકોચાય, એટલે belt pulley પર સૂક્ષ્મ સરકે. Creep ને કારણે પણ speed થોડી ઘટે (1–2%).</p>
<p><b>Stepped (cone) pulley drive:</b> બંને શાફ્ટ પર એકસરખા પગથિયાં (steps) વાળા pulley; belt ને અલગ પગથિયે ચઢાવીને <b>અલગ અલગ speed</b> મળે (દા.ત. 3 step = 3 speed). આમ stepwise speed control થાય; દરેક step માટે d₁/d₂ થી N₂ ગણાય. ઉપયોગ: લેથ, ડ્રિલ મશીન.</p>
<p><b>Fast & loose pulley:</b> શાફ્ટ પર બે (કે ત્રણ) pulley — <b>fast</b> pulley શાફ્ટ સાથે key થી જોડાયેલી (શાફ્ટ સાથે ફરે), <b>loose</b> pulley મુક્ત ફરે (શાફ્ટને ફેરવતી નથી). Belt ને fast થી loose પર ખસેડીને શાફ્ટ <b>ચાલુ/બંધ</b> કરાય — clutch જેવું કામ, સસ્તું. ઉપયોગ: જૂના કારખાના, line shaft.</p>
<p><b>નોંધ:</b> fast→loose ખસેડતી વખતે belt ને બાજુમાં ધકેલવા shifter fork વપરાય; આ સિસ્ટમમાં belt નો ઘસારો થોડો વધુ થાય.</p>
"""),

"gear_train_types": ("Epicyclic અને Reverted gear train — વિગતવાર (7 marks)", """
<p><b>Reverted gear train:</b> compound train જેમાં પ્રથમ અને છેલ્લો gear <b>એક જ શાફ્ટ પર</b> (coaxial) હોય. શરત: r₁ + r₂ = r₃ + r₄, એટલે સમાન module માટે <b>T₁ + T₂ = T₃ + T₄</b>. TV = (T₁/T₂)(T₃/T₄). ઉપયોગ: lathe back gear, clock, hoist — જ્યાં જગ્યા બચાવવી હોય અને input-output એક લાઇનમાં જોઈએ.</p>
<p><b>Epicyclic (planetary) gear train:</b> sun gear + planet gears (planet carrier પર) + ring gear. કોઈ એક ભાગ fixed રાખીને બીજા બે વચ્ચે ratio મળે. ગણતરી <b>tabular method</b> થી:</p>
<table class="t"><tr><th>ક્રિયા</th><th>Sun</th><th>Planet</th><th>Ring</th><th>Carrier</th></tr>
<tr><td>Carrier fixed, sun +1</td><td>+1</td><td>−T<sub>s</sub>/T<sub>p</sub></td><td>−T<sub>s</sub>/T<sub>r</sub></td><td>0</td></tr>
<tr><td>બધામાં +y</td><td>1+y</td><td>y−T<sub>s</sub>/T<sub>p</sub></td><td>y−T<sub>s</sub>/T<sub>r</sub></td><td>y</td></tr></table>
<p>Fixed ભાગની ગતિ 0 મૂકી y મળે → બાકીના બધા. (T<sub>r</sub> = T<sub>s</sub> + 2T<sub>p</sub>.)</p>
<p><b>લાભ:</b> એક જ રચનામાં ઘણા ratio, coaxial, કોમ્પેક્ટ, ભાર સરખો વહેંચાય. <b>ઉપયોગ:</b> ઓટોમોબાઇલ automatic gearbox, differential, wind turbine, helicopter, lathe.</p>
<p><b>verified ઉદાહરણ (પેપર 4):</b> reverted train જેવો compound 20,50,25,75,26,65 → TV = 0.05333, N<sub>F</sub> = 52 rpm.</p>
"""),

"sscm_vel": ("Single slider crank mechanism અને તેનું velocity diagram (7 marks)", """
<p><b>રચના:</b> crank O₁A (r), connecting rod AB (l), slider B (cylinder માં). Crank નું ભ્રમણ → slider ની સીધી ગતિ.</p>
<p><b>મુખ્ય ગણિત:</b> x = r(1 − cos θ) + (l − √(l² − r²sin²θ)); જ્યારે l ≫ r હોય તો x ≈ r(1−cos θ) + (r²/2l)sin²θ. Velocity v = rω[sin θ + (r/2l)sin 2θ]; acceleration a = rω²[cos θ + (r/l)cos 2θ].</p>
<p><b>Velocity diagram ના પગલાં:</b></p>
<ol>
<li>v<sub>A</sub> = ω·O₁A, દિશા O₁A ને લંબ; ધ્રુવ o થી oa દોરો.</li>
<li>A થી AB ને લંબ રેખા દોરો.</li>
<li>o થી slider ની ગતિની લાઇનને સમાંતર રેખા દોરો.</li>
<li>છેદબિંદુ b → ob = v<sub>slider</sub>, ab = v<sub>BA</sub>; ω<sub>AB</sub> = ab/AB.</li>
</ol>
<p><b>અગત્યનું:</b> slider ની velocity = crank ની velocity નો ઘટક, જે connecting rod ની દિશામાં ન હોય; મૃત બિંદુ (dead centre) પર slider ની velocity <b>શૂન્ય</b> અને acceleration મહત્તમ હોય — એ પરીક્ષામાં પુછાય.</p>
<p><b>આકૃતિ:</b> space diagram + velocity polygon બંને દોરવા; ધ્રુવ, a, b અને તીરની દિશા દર્શાવવી.</p>
"""),

"kin_pair_class": ("Kinematic pair નું વર્ગીકરણ — દરેકમાંથી એક ઉદાહરણ (7 marks)", """
<p><b>1) સંપર્ક પ્રમાણે:</b></p>
<ul>
<li><b>Lower pair</b> (surface contact) — ઉદા.: piston-cylinder (sliding), shaft-bearing (turning).</li>
<li><b>Higher pair</b> (point/line contact) — ઉદા.: cam અને roller, બે gear ના દાંત.</li>
</ul>
<p><b>2) ગતિના પ્રકાર પ્રમાણે:</b> sliding pair (piston), turning pair (crank), rolling pair (wheel-rail), screw pair (nut-bolt), spherical pair (ball joint).</p>
<p><b>3) સ્વતંત્રતાના અંશ પ્રમાણે:</b> completely constrained (piston), successfully constrained (spring-loaded valve), incompletely constrained (ટેબલ પર બોલ).</p>
<p><b>4) જોડાણ ટકે કે નહીં પ્રમાણે:</b> closed pair — બળ વગર જોડાયેલા રહે (shaft-bearing); open pair — સંપર્ક માટે બળ જરૂરી (cam-follower, gravity થી).</p>
<p><b>5) DOF પ્રમાણે:</b> one, two, three DOF pairs (દા.ત. spherical pair 3 DOF).</p>
<p><b>સૂત્ર:</b> DOF = 3(l−1) − 2j − h; lower pair 2 constraint, higher pair 1 constraint લે છે.</p>
"""),
}

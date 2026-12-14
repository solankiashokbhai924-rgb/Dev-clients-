# -*- coding: utf-8 -*-
# 4-mark topics
C4 = {

"clutch_single": ("Single plate clutch — રચના, કાર્ય, sketch અને multi-plate સાથે તફાવત", """
<p><b>Friction clutch ના પ્રકારો:</b> (1) Single plate (2) Multi-plate (3) Cone (4) Centrifugal (5) Diaphragm spring (6) Semi-centrifugal (7) Electromagnetic.</p>
<p><b>Single plate clutch ની રચના:</b></p>
<ul>
<li><b>Flywheel</b> — engine ની શાફ્ટ પર, એક સપાટ ઘર્ષણ-સપાટી.</li>
<li><b>Friction plate (disc)</b> — બંને બાજુ friction lining ચઢેલી; gearbox ની શાફ્ટ (clutch shaft) પર <b>splined</b> રીતે બેસે એટલે ફરે પણ આગળ-પાછળ સરકી શકે.</li>
<li><b>Pressure plate</b> — spring ના બળથી disc ને flywheel સામે દબાવે.</li>
<li><b>Springs</b> (કેટલાક helical કે એક diaphragm) — દબાણ આપે.</li>
<li><b>Clutch cover + release bearing + fork/pedal</b> — pedal દબાવતાં spring દબાય અને plate છૂટી પડે.</li>
</ul>
<p><b>કાર્ય (working):</b> Pedal છોડેલો હોય ત્યારે spring pressure plate ને disc સામે દબાવે → ઘર્ષણથી flywheel ની ગતિ disc ને અને ત્યાંથી gearbox ને પહોંચે (<b>engaged</b>). Pedal દબાવતાં release bearing spring ને દબાવે, plate પાછી ખસે, દબાણ શૂન્ય થાય → સંપર્ક તૂટે (<b>disengaged</b>) અને gear બદલી શકાય. ધીરે ધીરે pedal છોડતાં ઘસરકો (slip) થઈને ગાડી સરળતાથી ઉપડે.</p>
<p><b>સૂત્ર (uniform wear — વ્યવહારમાં):</b> T = μ·W·r<sub>m</sub>, r<sub>m</sub> = (r₁+r₂)/2, p·r = C; બે સપાટી હોવાથી <b>T<sub>total</sub> = 2·μ·W·r<sub>m</sub></b>; power P = 2πNT/60.</p>
<p><b>Single vs Multi-plate:</b></p>
<table class="t"><tr><th>Single plate</th><th>Multi-plate</th></tr>
<tr><td>2 ઘર્ષણ સપાટી, 1 disc</td><td>ઘણી discs → n સપાટી (n = plates − 1)</td></tr>
<tr><td>ઓછું torque; કાર, ટ્રક (હલકા)</td><td>મોટું torque, ઓછી જગ્યામાં; બાઇક, રેસિંગ કાર, મશીન ટૂલ</td></tr>
<tr><td>ઠંડક સરળ, ખર્ચ ઓછો</td><td>ઠંડક અઘરી, ખર્ચ વધુ, વધુ ઘસારો</td></tr>
<tr><td>ઓછું axial force જોઈએ</td><td>ઊંચું axial force પણ torque ઘણું વધુ</td></tr></table>
<p><b>Sketch માં દર્શાવવાનું:</b> flywheel, friction disc (spline સાથે), pressure plate, spring, clutch shaft, release bearing, pedal — દરેકને નામ આપો. (આકૃતિ માટે પેપર 1, 5, 10 ના ઉકેલમાં દોરેલી આકૃતિ જુઓ.)</p>
"""),

"vib_types": ("Vibration ના પ્રકારો — Longitudinal, Transverse, Torsional, Free, Forced (sketch સાથે)", """
<p><b>વ્યાખ્યા:</b> સંતુલન સ્થાન (mean position) ફરતે પિંડની આગળ-પાછળની આવર્ત (periodic) ગતિને vibration કહે છે.</p>
<p><b>1) Longitudinal vibration:</b> ગતિ <b>સળિયા/સ્પ્રિંગની લંબાઈની દિશામાં</b> થાય — સ્પ્રિંગ દબાય-લંબાય. ઉદા.: spring-mounted engine, train ના buffer. Natural frequency: f = (1/2π)√(k/m).</p>
<p><b>2) Transverse vibration:</b> ગતિ લંબ દિશામાં — શાફ્ટ કે beam <b>વચ્ચેથી ઉપર-નીચે</b> થાય. ઉદા.: શાફ્ટનું whirling, પુલનું કંપન. f = (k/2π)√(g/δ) જેવું (δ = static deflection).</p>
<p><b>3) Torsional vibration:</b> શાફ્ટ પોતાની <b>અક્ષ ફરતે</b> થોડો ટ્વિસ્ટ થઈને પાછો આવે — જેમ કે દોરીમાં લટકાવેલી disc. ઉદા.: engine crank shaft, turbine shaft.</p>
<p><b>4) Free vibration:</b> બહારનું બળ નહીં; ફક્ત શરૂઆતના disturbance પછી પોતાની natural frequency પર કંપન. Amplitude ધીમે ધીમે ઘટે (damping).</p>
<p><b>5) Forced vibration:</b> બહારના સતત periodic બળથી કંપન; frequency = બહારના બળની frequency; resonance નું જોખમ.</p>
<p><b>6) Damped vibration:</b> ઘર્ષણ/દ્રવ-અવરોધ ને કારણે amplitude ઘટતું જાય (under-damped, critically damped, over-damped).</p>
<p><b>કંપનનાં કારણો:</b> unbalance, reciprocating ભાગોનું inertia, ઘસાયેલા/ખામીયુક્ત ભાગ, અચાનક આંચકા, ઘર્ષણ, નબળો foundation, resonance. <b>ઉપાય:</b> balancing, isolators (rubber/spring), damper, critical speed ટાળવી, સારું lubrication, rigid foundation.</p>
"""),

"quick_return": ("Quick Return Mechanism — crank & slotted lever (sketch સાથે)", """
<p><b>જરૂરિયાત:</b> shaper, planer, slotter જેવા મશીનમાં <b>cutting stroke ધીમો</b> અને <b>return stroke ઝડપી</b> જોઈએ, જેથી cutting માં પૂરો સમય મળે અને કામ વધુ થાય. આ માટે quick return mechanism વપરાય.</p>
<p><b>ટાઇપ:</b> (1) Whitworth quick return (slider-crank નું બીજું inversion) (2) Crank and slotted lever quick return (ત્રીજું inversion) (3) Oscillating cylinder (4) Hydraulic quick return.</p>
<p><b>Crank and slotted lever ની રચના:</b> એક ફરતો <b>crank</b> જેના છેડે slider (block) લાગેલો; તે block <b>slotted lever</b> ની લાંબી ખાંચમાં સરકે. Lever નો એક છેડો સ્થિર pivot પર ફરે. Lever ના બીજા છેડે connecting rod થી <b>ram (tool)</b> જોડાયેલો, જે આડી ગાઇડમાં સરકે.</p>
<p><b>કાર્ય:</b> Crank સતત ફરે; block slot માં સરકતાં lever ઓસીલેટ (ઝૂલે) થાય; lever નો છેડો ram ને આગળ-પાછળ ધકેલે. Crank જ્યારે cutting વિસ્તારમાં ફરે ત્યારે lever ધીમે ઝૂલે (મોટો કોણ) અને return માં ઝડપથી (નાનો કોણ) — એટલે <b>ઝડપી પરત</b>.</p>
<p><b>Quick return ratio:</b> QR = cutting વખતનો કોણ / return વખતનો કોણ = (360° − 2α)/(2α) જેવું; જ્યાં α = crank નું position. સામાન્ય રીતે 3:2 થી 2:1.</p>
<p><b>ઉપયોગ:</b> shaper (સૌથી પ્રખ્યાત), planer, slotter, Whitworth — જ્યાં ઝડપી return થી ઉત્પાદકતા વધે.</p>
"""),

"bal_same_plane": ("એક જ plane માં ફરતા masses નું balancing — analytical અને graphical (ગણેલું ઉદાહરણ સાથે)", """
<p><b>સિદ્ધાંત:</b> જ્યારે બધા mass એક જ plane માં ફરે, ત્યારે બધા કેન્દ્રત્યાગી બળ એક જ plane માં હોય — એટલે ફક્ત <b>બળનું સંતુલન</b> (ΣF = 0) જરૂરી, couple નહીં. શરત:</p>
<p style="text-align:center"><b>Σ m·r·cos θ = 0</b> અને <b>Σ m·r·sin θ = 0</b></p>
<p><b>Analytical પગલાં:</b> (1) દરેક mass માટે m·r ગણો (2) reference (દા.ત. A) થી કોણ θ લો (3) આડો ઘટક Σm·r cos θ અને ઊભો ઘટક Σm·r sin θ ગણો (4) પરિણામી R = √(x² + y²) અને કોણ θ = tan⁻¹(y/x) (5) balancing mass m<sub>b</sub> = R/r<sub>b</sub>, અને તેને <b>પરિણામની વિરુદ્ધ દિશામાં</b> (180° + θ) મૂકો.</p>
<p><b>ગણેલું ઉદાહરણ (પેપર 4, W-2025 OLD):</b> A(200 kg, r 0.2 m, 0°), B(300, 0.15, 45°), C(240, 0.25, 120°), D(260, 0.3, 255°):</p>
<p>m·r = 40, 45, 60, 78 kg·m. Σx = 40 + 45cos45 + 60cos120 + 78cos255 = <b>21.63</b>; Σy = 0 + 45sin45 + 60sin120 + 78sin255 = <b>8.44</b>. પરિણામી R = <b>23.22 kg·m</b>, કોણ = <b>21.31°</b>. r<sub>b</sub> = 0.2 m લેતાં balancing mass = 23.22/0.2 = <b>116.1 kg</b>, કોણ = 21.31° + 180° = <b>201.31°</b>.</p>
<p><b>Graphical method:</b> યોગ્ય scale પર m·r ને vectors તરીકે ક્રમશઃ જોડો (vector polygon) — છેલ્લી બાજુ જે બંધ કરે તે balancing mass નો vector; તેની લંબાઈ scale થી અને કોણ protractor થી મળે. બંને રીતે એ જ જવાબ આવે — એટલે ચકાસણી થઈ જાય.</p>
"""),

"chain_adv": ("Chain drive — ફાયદા/ગેરફાયદા (4 marks)", """
<p><b>ફાયદા:</b> (1) Slip નહીં — <b>positive</b> velocity ratio. (2) ટૂંકા centre distance પર belt કરતાં વધુ power. (3) ઓછું initial tension, bearing પર ઓછો ભાર. (4) ઉષ્મા/તેલ/ભેજથી ઓછું અસર પામે. (5) એક chain થી અનેક શાફ્ટ ચલાવી શકાય. (6) ઓછી જગ્યામાં મોટું ratio, લાંબું આયુષ્ય. (7) 100% efficiency સુધી (belt કરતાં વધુ).</p>
<p><b>ગેરફાયદા:</b> (1) વજન અને ખર્ચ વધુ. (2) lubrication જરૂરી. (3) અવાજ અને સમય જતાં chain stretch → adjustment. (4) ઊંચી ઝડપે chordal action/vibration; ઊંચી speed માટે યોગ્ય નહીં. (5) તૂટે તો જોખમ — cover જરૂરી. (6) લાંબા અંતર માટે યોગ્ય નહીં. (7) પર્યાવરણમાં ધૂળ/કણ જાય તો ઘસારો.</p>
<p><b>પ્રકાર:</b> roller chain (સામાન્ય), silent/inverted tooth chain (શાંત, ઊંચી ઝડપ), block chain, detachable chain. <b>ઉપયોગ:</b> સાયકલ, બાઇક, કન્વેયર, ટાઇમિંગ, ખેતીના સાધનો.</p>

{{FIG:chain_drive}}"""),

"cone_clutch": ("Cone clutch — રચના, કાર્ય, લાભ-ગેરલાભ", """
<p><b>રચના:</b> એક <b>શંકુ આકારનો (cone)</b> ભાગ (લાકડું/લેદર/ફેબ્રિક lining ચઢેલો) જે બીજા <b>ખોખરા (funnel-shaped)</b> ભાગમાં બરાબર બેસે. ફ્લાયવ્હીલ સાથે ખોખરો ભાગ જોડાયેલો; શંકુ ભાગ સ્પ્રિંગના બળથી અંદર દબાયેલો રહે. Pedal/lever થી શંકુને પાછો ખેંચીને clutch છૂટું કરાય.</p>
<p><b>કાર્ય:</b> સ્પ્રિંગ શંકુને ખોખરા ભાગમાં દબાવે → શંકુની <b>તિરછી સપાટી</b> પર ઘર્ષણ થાય → ગતિ પસાર થાય. જ્યારે axial બળ W લાગે ત્યારે સપાટી પરનું સામાન્ય બળ W/sin α થાય (α = અર્ધ શંકુકોણ) — એટલે સમાન બળ માટે <b>વધુ ઘર્ષણબળ</b> અને વધુ torque.</p>
<p><b>સૂત્ર:</b> T = μ·W·r<sub>m</sub> / sin α &nbsp;(uniform wear; r<sub>m</sub> = mean radius)</p>
<p><b>લાભ:</b> (1) ઓછા axial બળે મોટું torque (સપાટી 2-3 ગણી અસરકારક) (2) જગ્યા ઓછી (3) સરળ રચના (4) સારું ઘર્ષણ.</p>
<p><b>ગેરલાભ:</b> (1) જો α ≤ ઘર્ષણકોણ હોય તો <b>self-locking</b> — છૂટું ન થાય, એટલે α ≈ 12.5° રાખવો પડે (2) થોડું અસંતુલન કે ઘસારો હોય તો cone jam થાય, બંને સપાટી બરાબર સંપર્કમાં ન આવે (3) ઝડપી ફેરબદલ માટે યોગ્ય નહીં (4) ઉષ્મા ઓછી વિખેરાય.</p>
<p><b>ઉપયોગ:</b> જૂની કાર, ટ્રેક્ટર, મશીન ટૂલ; આજે મુખ્યત્વે single/multi-plate વપરાય.</p>
"""),

"epicyclic": ("Epicyclic (planetary) gear train — રચના, કાર્ય અને ઉપયોગ", """
<p><b>રચના:</b> (1) <b>Sun gear</b> — મધ્યમાં (2) <b>Planet gears</b> — sun ની આસપાસ ફરે, એકબીજા સાથે <b>planet carrier</b> થી જોડાયેલા (3) <b>Ring gear (annulus)</b> — અંદરના દાંતવાળો બહારનો gear. ત્રણમાંથી કોઈ એક ભાગ fixed, કોઈ એક input, કોઈ એક output — એ પ્રમાણે જુદા જુદા ratio.</p>
<p><b>કાર્ય (tabular method):</b> સૌથી સહેલી રીત — ટેબલ બનાવો:</p>
<table class="t"><tr><th>ક્રિયા</th><th>Sun (T<sub>s</sub>)</th><th>Planet (T<sub>p</sub>)</th><th>Ring (T<sub>r</sub>)</th><th>Carrier</th></tr>
<tr><td>Carrier fixed, sun +1</td><td>+1</td><td>−(T<sub>s</sub>/T<sub>p</sub>)</td><td>−(T<sub>s</sub>/T<sub>r</sub>)</td><td>0</td></tr>
<tr><td>બધાને +y ઉમેરો</td><td>y+1</td><td>y−T<sub>s</sub>/T<sub>p</sub></td><td>y−T<sub>s</sub>/T<sub>r</sub></td><td>y</td></tr></table>
<p>પછી જે ભાગ fixed હોય તેની ગતિ 0 મૂકીને y શોધો — બાકીના બધા મળી જાય. (અહીં T<sub>r</sub> = T<sub>s</sub> + 2T<sub>p</sub>.)</p>
<p><b>લાભ:</b> (1) એક જ રચનામાં ઘણા speed ratio (gear બદલ્યા વગર) (2) <b>coaxial</b> — input-output એક જ લાઇનમાં (3) ઓછી જગ્યામાં મોટું reduction (4) ભાર સરખો વહેંચાય (ઘણા planet).</p>
<p><b>ઉપયોગ:</b> ઓટોમોબાઇલ <b>automatic gearbox</b> (planetary gear set), differential નું Epicyclic arrangement, lathe back gear, winding machine, helicopter rotor drive, clock.</p>
"""),

"flywheel_num": ("Flywheel ના mass/energy ના numerical — સૂત્રો અને verified જવાબ", """
<p><b>મુખ્ય સૂત્રો:</b></p>
<ul>
<li>I = m·k² (k = radius of gyration)</li>
<li>ΔE = ½·I·(ω₂² − ω₁²) = I·ω²·C<sub>s</sub></li>
<li>C<sub>s</sub> (coefficient of fluctuation of speed) = (N₁ − N₂)/N</li>
<li>ω = 2πN/60; અને rim માટે σ = ρ·v² (centrifugal stress), v = πDN/60</li>
</ul>
<p><b>(1) પેપર 6 (W-2022) Q.4(b):</b> flywheel નું વજન 3 kN, k = 1.6 m; ઝડપ 315 → 340 rpm. Energy stored શોધો:</p>
<p>m = 3000/9.81 = <b>305.8 kg</b>; I = 305.8 × 1.6² = <b>782.9 kg·m²</b>; ω₁ = 32.99 rad/s, ω₂ = 35.60 rad/s; ΔE = ½ × 782.9 × (35.60² − 32.99²) = <b>70.29 kJ</b>.</p>
<p><b>(2) પેપર 6 Q.4(b) OR:</b> 6.5 tonne, k = 1.8 m, ΔE = 56 kN·m, mean speed 120 rpm → I = 6500 × 1.8² = 21 060 kg·m²; ω = 12.566 rad/s; C<sub>s</sub> = 56 000/(21 060 × 12.566²) = 0.01684 = <b>1.684%</b>; N₁ = <b>121.01 rpm</b>, N₂ = <b>118.99 rpm</b>.</p>
<p><b>(3) પેપર 1 (S-2026) Q.4:</b> 120 kW, 240 rpm, 2% fluctuation, ρ = 7800 kg/m³ — casting ના પરિમાણ સુધીનો સંપૂર્ણ verified ઉકેલ: I = <b>1187.4 kg·m²</b>, v = <b>22.65 m/s</b>, D = <b>1.802 m</b>, m = <b>1462.5 kg</b>, rim thickness t = <b>91 mm</b>, width b = <b>182 mm</b> (પેપર 1 Q.4(c) માં step-by-step).</p>
<p><b>પગલાં યાદ રાખો:</b> (1) ω શોધો (2) ΔE શોધો (T<sub>max</sub>−T<sub>mean</sub> ના ક્ષેત્રફળથી કે આપેલા C<sub>e</sub> થી) (3) I = ΔE/(ω²C<sub>s</sub>) (4) m = I/k² કે v પરથી mass (5) σ = ρv² થી પરિમાણ ચકાસો.</p>
"""),

"gear_adv": ("Gear drive — ફાયદા અને ગેરફાયદા", """
<p><b>ફાયદા:</b> (1) <b>ચોક્કસ velocity ratio</b> — slip નહીં (belt જેવી લપસણી નહીં) → ઘડિયાળ, મશીન ટૂલ માટે ઉત્તમ. (2) ટૂંકા અંતરે <b>ખૂબ મોટી શક્તિ</b> પહોંચાડે (belt કરતાં ઘણી વધુ). (3) લાંબું આયુષ્ય, ભરોસાપાત્ર. (4) ઓછી જગ્યામાં મોટું reduction (worm/compound). (5) 98–99% efficiency (helical/worm માં થોડું ઓછું). (6) મોટા speed range માં કામ કરે; ઉષ્મા/તેલ/ભેજની અસર ઓછી. (7) દાંતની ગોઠવણથી દિશા (90°) પણ બદલી શકાય.</p>
<p><b>ગેરફાયદા:</b> (1) ઉત્પાદન ખર્ચ વધુ (ચોક્કસ machining જરૂરી). (2) લુબ્રિકેશન જરૂરી; નહીં તો ઘસારો/અવાજ. (3) ઊંચી ઝડપે અવાજ અને vibration (helical વાપરવાથી ઘટે). (4) ઓવરલોડ પર દાંત તૂટે/છૂટી જાય (belt જેવું સલામતી-વાલ્વ નહીં). (5) લાંબા centre distance માટે યોગ્ય નહીં. (6) ડસ્ટ/કણ જાય તો ઘસારો; ઓઇલ સીલ જરૂરી. (7) વજન વધુ.</p>
<p><b>ઉપયોગ:</b> ઓટોમોબાઇલ gearbox, મશીન ટૂલ, ઘડિયાળ, ક્રેન, wind turbine.</p>
"""),

"inv_fourbar": ("Four bar chain ના inversions — યાદી અને એકની સમજૂતી", """
<p>Four bar chain ના ચાર link: fixed frame, crank, coupler, lever. દરેક link ને fix કરવાથી ચાર inversion:</p>
<ul>
<li><b>1) Fixed = frame:</b> <b>Four bar mechanism</b> (crank-rocker, double-crank/parallelogram, double-rocker) — દા.ત. coupling rod of locomotive, watt's indicator mechanism.</li>
<li><b>2) Fixed = crank (shortest link):</b> <b>Beam engine</b> (પ્રથમ inversion તરીકે પણ ઓળખાય) — beam ઓસીલેટ થાય, પિસ્ટન સીધી લાઇનમાં.</li>
<li><b>3) Fixed = coupler:</b> <b>Double crank</b> — બંને શાફ્ટ સતત ફરે (દા.ત. coupling rod of locomotive, જ્યાં બંને wheel સાથે જોડાય).</li>
<li><b>4) Fixed = lever:</b> <b>Oscillating cylinder / crank & slotted lever</b> જેવી રચના.</li>
</ul>
<p><b>કોઈ એકની સમજૂતી — Beam engine:</b> beam એ લીવર છે જે મધ્યમાં support પર ઓસીલેટ થાય. એક છેડે connecting rod-crank (ફરતી ગતિ આપે) અને બીજા છેડે piston rod. તેથી <b>crank નું ભ્રમણ → beam નું ઓસીલેશન → પિસ્ટનની સીધી ગતિ</b>. લાભ: piston પર બાજુનું બળ લાગે નહીં; ધીમા, મોટા પંપ માટે ઉત્તમ.</p>
<p><b>યાદ રાખો:</b> Grashof ની શરત — સૌથી નાનો + સૌથી મોટો link નો સરવાળો ≤ બાકીના બે link નો સરવાળો હોય તો ઓછામાં ઓછો એક link સંપૂર્ણ ભ્રમણ કરી શકે (crank).</p>
"""),

"rope_brake": ("Rope brake dynamometer — રચના, કાર્ય, સૂત્ર", """
<p><b>રચના:</b> શાફ્ટ પર એક <b>pulley</b> (અથવા ફ્લાયવ્હીલ). તેના પર 2–3 ફેરા <b>rope</b> લપેટાયેલી; rope ના એક છેડે <b>spring balance</b> અને બીજા છેડે <b>weight (W)</b> લટકાવેલું. Rope પર લાકડાના block પણ લગાડી શકાય (ઘર્ષણ વધારવા).</p>
<p><b>કાર્ય:</b> Engine ચાલુ થાય ત્યારે rope pulley પર ઘસાય; ઘર્ષણથી ઉત્પન્ન થયેલો torque rope ને ખેંચે — જે spring balance ના reading (S) અને weight (W) ના તફાવત તરીકે દેખાય. આમ engine નો torque માપી શકાય.</p>
<p style="text-align:center"><b>T = (W − S)·R</b> &nbsp;&nbsp; જ્યાં R = pulley ની ત્રિજ્યા + rope ની જાડાઈ/2 (effective radius)</p>
<p style="text-align:center"><b>Brake power (B.P.) = 2πNT/60</b> watt</p>
<p><b>લાભ:</b> (1) સરળ, સસ્તું (2) મોટા engine માટે પણ યોગ્ય (3) લાંબા સમય સુધી ચલાવી શકાય. <b>ગેરલાભ:</b> (1) rope નો ઘસારો અને ઉષ્મા (2) reading થોડી અચોક્કસ (friction બદલાય) (3) rope ને ઠંડુ કરવા પાણી જરૂરી (4) જગ્યા વધુ લાગે. <b>ઉપયોગ:</b> lab માં engine/motor ની brake power માપવા.</p>
"""),

"strut_machine": ("Structure vs Machine vs Mechanism — તફાવત (ઉદાહરણ સાથે)", """
<table class="t"><tr><th>Structure</th><th>Machine</th><th>Mechanism</th></tr>
<tr><td>DOF = 0; કોઈ સાપેક્ષ ગતિ નહીં</td><td>DOF ≥ 1; ગતિ છે</td><td>DOF = 1; નિશ્ચિત (constrained) ગતિ</td></tr>
<tr><td>ફક્ત load/force ઊંચકે</td><td>Force લઈને ઉપયોગી work કરે / energy રૂપાંતર કરે</td><td>ફક્ત ગતિનું સંચાર કરે, force/work નહીં</td></tr>
<tr><td>Design: strength/stress મુખ્ય</td><td>Design: kinematics + strength + power</td><td>Design: ફક્ત kinematics (velocity/acceleration)</td></tr>
<tr><td>ઉદા.: પુલ, ટ્રસ, મકાન ફ્રેમ, ટેબલ</td><td>ઉદા.: IC engine, lathe, crane, વોશિંગ મશીન</td><td>ઉદા.: four bar chain, slider crank, cam-follower</td></tr>
<tr><td>ભાગ સ્થિર, ઘસારો નહીં</td><td>ભાગ ઘસાય, lubrication જરૂરી</td><td>ભાગ ઘસાય, પણ power transmission નહીં</td></tr></table>
<p><b>સંબંધ:</b> દરેક machine માં એક કે વધુ mechanism હોય; દરેક mechanism એ kinematic chain નું એક link fix કરીને બનેલું; અને structure માં ગતિ જ નથી એટલે એ mechanism નથી. ઉદા.: સાયકલ — frame = structure, પેડલ-ચેઇન-ચક્ર = mechanism, આખું સાયકલ = machine.</p>

{{FIG:structure_vs_machine}}"""),

"thrust": ("Thrust bearing ના પ્રકારો અને તેમના ઉપયોગ (4 marks)", """
<p><b>થ્રસ્ટ બેરિંગ</b> = <b>અક્ષીય (axial) ભાર</b> ઊંચકતું bearing; ઊભી શાફ્ટ કે axial thrust વાળી શાફ્ટ માટે.</p>
<ul>
<li><b>Foot step (pivot) bearing:</b> ઊભી શાફ્ટનો છેડો નીચેના સ્થિર પદ પર ટેકવાય — ઊભા પંપ, ટર્બાઇન.</li>
<li><b>Flat collar bearing:</b> શાફ્ટ પર collar, સ્થિર સપાટી પર ફરે — મધ્યમ ભાર, સરળ રચના.</li>
<li><b>Multi-collar bearing:</b> અનેક collar → ભાર ઘણા ભાગમાં વહેંચાય → મોટો ભાર (ટર્બાઇન, મોટા પંપ).</li>
<li><b>Conical pivot bearing:</b> શંકુ આકાર — self-centering, નાનો-મધ્યમ ભાર (ઘડિયાળ, સૂક્ષ્મ યંત્ર).</li>
<li><b>Michell / Kingsbury (tilting pad):</b> ઝૂલતા pad પર oil film — ઓછું ઘર્ષણ, મોટા hydro-generator/ટર્બાઇન.</li>
<li><b>Ball/roller thrust bearing:</b> rolling element — ઓછું ઘર્ષણ, ઊંચી ઝડપ, ઓટોમોબાઇલ/મોટર.</li>
</ul>
<p><b>સૂત્ર (uniform wear):</b> એક collar માટે T = μ·W·(r₁+r₂)/2; n collars માટે T = n·μ·W·(r₁+r₂)/2; power lost = 2πNT/60. <b>Uniform pressure:</b> T = (2/3)·μ·W·(r₂³−r₁³)/(r₂²−r₁²).</p>
"""),

"tmd_4s": ("Turning Moment Diagram — four-stroke I.C. engine અને double acting steam engine", """
<p><b>Four-stroke I.C. engine (720° = 2 revolution):</b></p>
<ul>
<li><b>0°–180° Suction:</b> નાનું ઋણ torque (gas ખેંચવું પડે).</li>
<li><b>180°–360° Compression:</b> ઋણ torque, ક્રમશઃ વધતું (વધતું દબાણ વિરોધ).</li>
<li><b>360°–540° Expansion/power:</b> <b>મોટું ધન torque</b>, શિખર 370°–380° આસપાસ — આ જ energy આપે.</li>
<li><b>540°–720° Exhaust:</b> નાનું ઋણ torque.</li>
</ul>
<p>એટલે આલેખમાં એક ઊંચો ધન શિખર + ત્રણ નાના ઋણ ભાગ. Mean torque ની રેખા દોરતાં <b>ΔE = mean line ઉપરના ક્ષેત્રફળ − નીચેના ક્ષેત્રફળ</b> મળે, જે flywheel નું size નક્કી કરે. એક જ cylinder માં fluctuation ખૂબ મોટી હોય છે; multi-cylinder માં શિખરો ઓવરલેપ થતાં fluctuation ઘટે.</p>
<p><b>Double acting steam engine (એક revolution = 360°):</b> દરેક stroke માં steam બંને બાજુ કામ કરે, એટલે <b>બે ધન શિખર</b> (દર 180° પર) મળે અને mean torque ની નજીક જ રહે → <b>fluctuation ઓછી</b>, flywheel નાનું પૂરતું. આલેખમાં લગભગ સાઈન-તરંગ જેવો આકાર દેખાય.</p>
<p><b>ઉપયોગ:</b> flywheel નું mass/આકાર નક્કી કરવા, engine ની smoothness સમજવા, અને ΔE ની ગણતરી કરવા.</p>
"""),

"bal_two_plane": ("એક rotating mass ને બે masses (જુદા planes) થી balancing", """
<p><b>સ્થિતિ:</b> એક mass m, radius r પર, plane A માં ફરે છે. તેને plane L અને plane M માં (અંતર a અને b સાથે) બે masses થી સંતુલિત કરવો છે — જેમ કે engine ના crank ને બે counterweights થી.</p>
<p><b>સિદ્ધાંત:</b> બે શરત પૂરી કરવી પડે: (1) બળ સંતુલન (2) couple સંતુલન. ગણતરીમાં mass ને reference plane માં લઈ જવા પડે — જેને <b>transferring the mass to reference plane</b> કહે છે.</p>
<p><b>પગલાં:</b> reference plane તરીકે L લો. તો M માં રહેલો mass m, L માં લાવતાં:</p>
<ul>
<li>L માં ઉમેરાતું બળ = m·r (પોતાનું)</li>
<li>અને એક <b>couple</b> = m·r·l ઉમેરાય (l = બે plane વચ્ચેનું અંતર)</li>
</ul>
<p>પછી: Σ(m·r) = 0 (બળ) અને Σ(m·r·x) = 0 (couple) — બે સમીકરણ, બે અજ્ઞાત (બે counterweight ના m·r). દરેક counterweight ને મૂળ mass ની <b>વિરુદ્ધ દિશામાં</b> (180° + θ) મૂકો.</p>
<p><b>ઉદાહરણ (પેપર 1/9):</b> 40 kg mass 0.12 m પર, plane A માં; બે counterweight plane L (0.1 m દૂર) અને M (0.4 m દૂર) માં, radius 0.2 m — બંનેના mass ઉપરના સમીકરણથી મળે.</p>
<p><b>નોંધ:</b> આ જ રીતે ઘણા masses ને ઘણા planes માં સંતુલિત કરાય (engine ના multi-cylinder balancing) — તેમાં દરેક plane માટે બળ અને couple નું ટેબલ બનાવાય.</p>
"""),

"brake_vs_dyn": ("Brake vs Dynamometer (4 marks)", """
<table class="t"><tr><th>Brake</th><th>Dynamometer</th></tr>
<tr><td>હેતુ: ગતિ <b>ધીમી કરવી / અટકાવવી</b></td><td>હેતુ: torque/power <b>માપવું</b></td></tr>
<tr><td>Energy ઉષ્મા રૂપે વેડફાય, ઉપયોગી output નહીં</td><td>Energy ઉષ્મા/વીજ રૂપે લેવાય, પણ મુખ્ય હેતુ માપન</td></tr>
<tr><td>વાહન, લિફ્ટ, ક્રેન, મશીન ટૂલ માં લગાડાય</td><td>Lab/test bench પર engine, motor, pump સાથે</td></tr>
<tr><td>Braking torque મોટું, લાંબા સમય નહીં</td><td>લાંબા સમય સુધી સ્થિર load પર ચલાવાય</td></tr>
<tr><td>પ્રકાર: block, band, internal expanding, disc</td><td>પ્રકાર: Prony, rope brake, band brake, eddy current, hydraulic, transmission</td></tr></table>
<p><b>ટૂંકમાં:</b> બંનેમાં ઘર્ષણ/અવરોધથી energy શોષાય; બ્રેક <b>કામ કરવા</b> માટે, dynamometer <b>માપવા</b> માટે. એટલે Prony brake જ lab માં dynamometer તરીકે વપરાય — ફરક ફક્ત હેતુ અને calibration નો.</p>
"""),

"diff_band": ("Differential band brake — રચના, કાર્ય અને બળનું સમીકરણ", """
<p><b>રચના:</b> ફરતો drum + લવચીક band. Band ના બે છેડા <b>lever</b> પર જુદી-જુદી બાજુએ જોડાયેલા (એક pivot ની અંદર/બહાર). Lever ને pivot પર ફરવા દેવાય; બળ P લગાડાય.</p>
<p><b>કાર્ય:</b> P લગાડતાં band drum પર દબાય → ઘર્ષણ → braking. Band ના tight બાજુનું તાણ T₁ અને slack બાજુનું T₂ હોય; બંને lever પર <b>વિરુદ્ધ ટોર્ક</b> આપે એટલે ચોખ્ખો torque ઓછો હોવા છતાં braking મળે — ઓછા P થી મોટું braking (self-energising).</p>
<p><b>સૂત્રો:</b></p>
<ul>
<li>T₁/T₂ = e<sup>μθ</sup> (θ = lap angle, rad)</li>
<li>Braking torque <b>T = (T₁ − T₂)·r</b></li>
<li>Lever સંતુલન: P·l + T₂·b = T₁·a (કે P·l = T₁·a − T₂·b) — a, b, l ની ગોઠવણ પ્રમાણે</li>
<li>જો T₂ નું ટોર્ક P ને <b>મદદ</b> કરે (T₂·b > T₁·a પ્રકારની ગોઠવણ) તો P = 0 પણ બ્રેક લાગી રહે → <b>self-locking</b>; એ ટાળવું પડે.</li>
</ul>
<p><b>લાભ:</b> ઓછા બળે મોટું braking, જગ્યા ઓછી, સરળ. <b>ગેરલાભ:</b> self-locking નું જોખમ, band ઘસાય, ઉષ્મા વધુ (ઠંડક જરૂરી). <b>ઉપયોગ:</b> hoist, crane, scooter/motorcycle ના કેટલાક brake, winding machine.</p>
"""),

"dyn_class": ("Dynamometer નું વર્ગીકરણ", """
<p><b>1) Absorption dynamometer</b> (energy ઉષ્મા રૂપે શોષે — ટૂંકા સમય માટે):</p>
<ul>
<li><b>Mechanical:</b> (a) <b>Prony brake</b> — lever + weight + spring balance (b) <b>Rope brake</b> — rope + weight + spring balance (c) <b>Band brake</b> dynamometer.</li>
<li><b>Hydraulic (water brake):</b> પાણીના અવરોધથી energy શોષે — મોટા engine માટે.</li>
<li><b>Eddy current dynamometer:</b> ચુંબકીય ક્ષેત્રથી વમળ-પ્રવાહ ઉત્પન્ન કરી energy શોષે — ચોક્કસ, નિયંત્રણ સરળ.</li>
<li><b>Fan brake / blower:</b> હવાના અવરોધથી.</li>
</ul>
<p><b>2) Transmission (torsion) dynamometer</b> — energy શોષતું નથી, ફક્ત <b>torque માપે</b> અને power પસાર થવા દે:</p>
<ul>
<li>Epicyclic gear train dynamometer, Torsion bar (shaft) dynamometer, Belt transmission dynamometer, Hydraulic dynamometer (transmission type).</li>
</ul>
<p><b>3) Driving dynamometer</b> — કેટલાક કિસ્સામાં મશીનને ચલાવવા માટે પોતે motor તરીકે કામ કરે (motoring test).</p>
<p><b>મુખ્ય સૂત્ર:</b> B.P. = 2πNT/60 watt; Prony/rope માં T = (W − S)·R.</p>

{{FIG:dyn_class_tree}}"""),

"governor_cf": ("Centrifugal governor — સિદ્ધાંત, કાર્ય અને શબ્દાવલિ", """
<p><b>સિદ્ધાંત:</b> Governor ના બોલ (fly-ball) ફરતા હોય ત્યારે તેના પર <b>કેન્દ્રત્યાગી બળ</b> F<sub>c</sub> = m·ω²·r લાગે. આ બળ બોલને બહાર ધકેલે, જ્યારે બોલનું વજન અને arm નું તાણ તેને અંદર ખેંચે. સંતુલન પર:</p>
<p style="text-align:center">m·ω²·r = m·g·tan α &nbsp;⟹&nbsp; <b>h = g/ω²</b> (Watt governor)</p>
<p>Speed વધે → F<sub>c</sub> વધે → બોલ ઉપર ઊઠે → sleeve ઉપર જાય → throttle valve ઓછું ખૂલે → engine ની speed ઘટે. Speed ઘટે તો ઊલટું. આમ <b>mean speed load પ્રમાણે સ્થિર</b> રહે.</p>
<p><b>શબ્દાવલિ:</b></p>
<ul>
<li><b>Height of governor (h):</b> governor ના spindle ના ધરી (axis) થી બોલના કેન્દ્ર સુધીનું ઊભું અંતર.</li>
<li><b>Equilibrium speed:</b> જે ઝડપે બોલ સંતુલિત રહે (સ્થિર સ્થિતિ) તે ઝડપ.</li>
<li><b>Mean equilibrium speed:</b> maximum અને minimum equilibrium speed ની સરેરાશ.</li>
<li><b>Sleeve lift:</b> sleeve ઉપર-નીચે જેટલું અંતર ખસે તે (લીવરની ગોઠવણ પ્રમાણે h માંથી ગણાય).</li>
<li><b>Sensitiveness:</b> (N₂ − N₁)/N — જેટલું વધુ, તેટલો governor વધુ સંવેદનશીલ. <b>Isochronism:</b> બધી speed પર સંતુલન (સૈદ્ધાંતિક). <b>Stability:</b> speed વધે તો બળ વધે એવું વર્તન. <b>Hunting:</b> સતત ઓવર-કરેક્શનથી થતું ઓસીલેશન.</li>
</ul>
"""),

"pair_class": ("Kinematic pairs — lower/higher અને વર્ગીકરણ (ઉદાહરણ સાથે)", """
<p><b>Lower pair:</b> બે link વચ્ચે <b>surface (ક્ષેત્ર) સંપર્ક</b> હોય અને સાપેક્ષ ગતિ sliding/turning હોય.</p>
<ul>
<li><b>Sliding pair</b> — piston અને cylinder, slider અને guide.</li>
<li><b>Turning (revolute) pair</b> — શાફ્ટ અને bearing, crank અને frame.</li>
<li><b>Screw pair</b> — nut અને bolt (helical).</li>
<li><b>Spherical (ball & socket)</b> — ball joint (ત્રણ દિશામાં ફરે).</li>
<li><b>Rolling pair</b> — wheel અને rail, ball bearing.</li>
</ul>
<p>લાભ: સંપર્ક ક્ષેત્ર મોટું → <b>દબાણ ઓછું, ઘસારો ઓછો</b>, લુબ્રિકેશન સરળ.</p>
<p><b>Higher pair:</b> સંપર્ક ફક્ત <b>બિંદુ કે રેખા</b> પર — cam અને follower, બે gear ના દાંત, roller અને cam, ball/roller bearing (કેટલીક વ્યાખ્યામાં). દબાણ ખૂબ વધુ, ઘસારો વધુ, પણ <b>જગ્યા ઓછી</b> અને ગમે તે ગતિ આપી શકાય (cam).</p>
<p><b>વર્ગીકરણના બીજા પ્રકાર:</b> (a) <b>Constrained</b> — એક જ ગતિ શક્ય (b) <b>Unconstrained</b> — ઘણી ગતિ શક્ય (c) <b>Successfully constrained</b> — બહારના બળથી એક ગતિ નિશ્ચિત (દા.ત. valve ને spring દબાવે) (d) <b>Closed pair</b> — બળ વગર જોડાયેલા રહે (bearing) (e) <b>Open pair</b> — સંપર્ક માટે બળ જરૂરી (cam-follower).</p>
"""),

"static_dynamic_bal": ("Static balancing vs Dynamic balancing", """
<table class="t"><tr><th>Static balancing</th><th>Dynamic balancing</th></tr>
<tr><td>બધા mass <b>એક જ plane</b> માં</td><td>masses <b>જુદા planes</b> માં</td></tr>
<tr><td>ફક્ત કુલ કેન્દ્રત્યાગી <b>બળ શૂન્ય</b> કરવું: Σ(m·r) = 0</td><td>બળ + <b>couple</b> બંને શૂન્ય: Σ(m·r) = 0 <b>અને</b> Σ(m·r·x) = 0</td></tr>
<tr><td>શાફ્ટ સ્થિર રાખતાં કોઈ દિશામાં ફરે નહીં</td><td>ફરતી વખતે bearing પર કોઈ resultant બળ/couple ન લાગે</td></tr>
<tr><td>સરળ, ઓછી ગણતરી</td><td>જટિલ, plane ટેબલ બનાવવું પડે</td></tr>
<tr><td>ઉદા.: પાતળી disc, ચક્ર (એક જ plane)</td><td>ઉદા.: crank shaft, multi-cylinder engine ની shaft, turbine rotor</td></tr></table>
<p><b>મહત્વનું:</b> <b>dynamic balance હોય તો static balance આપોઆપ હોય</b>, પણ static balance હોય તો પણ dynamic unbalance રહી શકે (કારણ કે બે વિરુદ્ધ mass જુદા planes માં હોય તો બળ સંતુલિત પણ couple બાકી).</p>
"""),

"vel_diagram_sscm": ("Relative velocity method — single slider crank / four link નું velocity diagram", """
<p><b>પગલાં (single slider crank):</b> link: crank OA (ω જાણીતું), connecting rod AB, slider B.</p>
<ol>
<li>યોગ્ય scale (દા.ત. 1 cm = 0.1 m/s) પસંદ કરો; space diagram દોરો.</li>
<li>Crank ની પરિધીય ઝડપ <b>v<sub>A</sub> = ω·OA</b> ગણો; દિશા OA ને લંબ.</li>
<li>Velocity diagram માં <b>o</b> (ધ્રુવ) લો; o થી v<sub>A</sub> ને સમાંતર <b>oa</b> દોરો.</li>
<li>A થી AB ને <b>લંબ</b> રેખા દોરો (B ની દિશા અજ્ઞાત પણ AB ને લંબ હોવી જોઈએ).</li>
<li>Slider ની ગતિ સીધી લાઇનમાં છે, એટલે o થી slider ની ગતિની લાઇનને <b>સમાંતર</b> રેખા દોરો.</li>
<li>બંને રેખાના છેદબિંદુ = <b>b</b>. તો <b>ob = v<sub>B</sub></b> (scale થી), <b>ab = v<sub>BA</sub></b>.</li>
<li>Connecting rod ની કોણીય ઝડપ ω<sub>AB</sub> = ab/AB.</li>
</ol>
<p><b>Four link mechanism માટે:</b> ચાર link — fixed O₂O₄, crank O₂A, coupler AB, lever O₄B. o થી v<sub>A</sub> (O₂A ને લંબ) દોરો; A થી AB ને લંબ રેખા; o થી O₄B ને લંબ રેખા — છેદબિંદુ b. તો ob = v<sub>B</sub>, ab = v<sub>AB</sub>.</p>
<p><b>મુખ્ય નિયમ:</b> કોઈ પણ link ના બે બિંદુના velocity ના vector નો તફાવત = સાપેક્ષ velocity, જે link ને <b>લંબ</b> હોય; અને ધ્રુવ o થી દોરેલો vector = ધરાવાની સાપેક્ષ absolute velocity.</p>
"""),

"watt_gov": ("Simple Watt governor — રચના, કાર્ય, સૂત્ર અને મર્યાદા", """
<p><b>રચના:</b> એક ઊભો <b>spindle</b> (ધરી) જે engine થી ફરે. તેના ઉપરના ભાગે બે <b>upper arms</b> અને નીચે <b>sleeve</b> પર બે <b>lower arms</b> જોડાયેલા; દરેક arm ના છેડે એક <b>બોલ (fly-ball)</b>. Sleeve ઉપર-નીચે સરકે અને લીવર થી throttle valve સાથે જોડાયેલો.</p>
<p><b>કાર્ય:</b> Spindle ફરે → બોલ પર કેન્દ્રત્યાગી બળ → બોલ બહાર-ઉપર જાય → sleeve ઉપર ખસે → throttle ઓછું ખૂલે → speed ઘટે. Speed ઘટે તો બોલ નીચે આવે, throttle ખૂલે, speed વધે.</p>
<p><b>સૂત્ર:</b> સંતુલનમાં m·ω²·r = m·g·tan α, અને r = h·tan α →</p>
<p style="text-align:center"><b>h = g/ω² = g/(2πN/60)² = 895/N²</b> (h મીટરમાં, N rpm માં)</p>
<p><b>મર્યાદા (limitations):</b> (1) ફક્ત <b>નીચી ઝડપ</b> (60–80 rpm) માટે યોગ્ય — ઊંચી ઝડપે h ખૂબ નાનું થઈ જાય (મશીન બેસી જાય). (2) બોલનું mass વધારવાથી <b>sensitiveness વધતી નથી</b> (h ફક્ત ω પર આધારિત). (3) લોડ બદલાતાં speed નો ફેરફાર મોટો. (4) ઘર્ષણથી ચોકસાઈ ઓછી. એટલે ઊંચી ઝડપ માટે Porter/Proell/Hartnell વપરાય.</p>
"""),

"band_block": ("Band and block brake — T<sub>n</sub>/T<sub>0</sub> નું સૂત્ર સાબિત કરો", """
<p><b>રચના:</b> લવચીક band પર ઘણા <b>block</b> (લાકડું) જડેલા; band drum પર લપેટાય. દરેક block નો કોણ 2θ (કુલ n block, કુલ lap = 2nθ).</p>
<p><b>સાબિતી (એક block પર વિચારો):</b> block ના બંને છેડે તાણ T<sub>1</sub> (tight) અને T<sub>2</sub> (slack) લો. Block ના સપાટી પરનું સામાન્ય બળ N; block પર લાગતા બળોનું સંતુલન (block ના કેન્દ્ર તરફ અને સ્પર્શીય દિશામાં):</p>
<p>સ્પર્શીય: T<sub>1</sub> − T<sub>2</sub> = μ·N &nbsp;&nbsp;&nbsp; લંબ: N = (T<sub>1</sub> + T<sub>2</sub>)·sin θ</p>
<p>બંને મળીને: T<sub>1</sub> − T<sub>2</sub> = μ·(T<sub>1</sub> + T<sub>2</sub>)·sin θ</p>
<p>∴ T<sub>1</sub>/T<sub>2</sub> = (1 + μ sin θ)/(1 − μ sin θ)</p>
<p>આ જ રીતે n block માટે ગુણાકાર કરતાં:</p>
<p style="text-align:center"><b>T<sub>n</sub>/T<sub>0</sub> = [(1 + μ sin θ)/(1 − μ sin θ)]<sup>n</sup></b></p>
<p>જ્યાં T<sub>n</sub> = tight side tension, T<sub>0</sub> = slack side, 2θ = એક block નો કોણ, n = block ની સંખ્યા. Braking torque = (T<sub>n</sub> − T<sub>0</sub>)·r.</p>
<p><b>નોંધ:</b> સાદા band brake માં θ સીધું આવે (T₁/T₂ = e<sup>μθ</sup>), block વાળામાં sin θ આવે — કારણ કે block ના સપાટી પર દબાણ સ્પર્શીય નહીં પણ block ને લંબ લાગે.</p>
"""),

"belt_num": ("Belt drive નું numerical (4 marks) — સૂત્ર અને verified જવાબ", """
<p><b>પેપર 4 (W-2025 OLD) Q.4(b) OR:</b> 600 mm diameter pulley, 200 rpm, μ = 0.25, lap angle = 160°, T<sub>max</sub> = 2500 N → power transmitted.</p>
<p><b>ઉકેલ:</b></p>
<ul>
<li>v = πDN/60 = π × 0.6 × 200/60 = <b>6.283 m/s</b></li>
<li>θ = 160° = 160 × π/180 = <b>2.7925 rad</b></li>
<li>T₁/T₂ = e<sup>μθ</sup> = e<sup>0.25×2.7925</sup> = e<sup>0.6981</sup> = <b>2.010</b></li>
<li>T₁ = T<sub>max</sub> = 2500 N → T₂ = 2500/2.010 = <b>1243.8 N</b></li>
<li>P = (T₁ − T₂)·v = (2500 − 1243.8) × 6.283 = 1256.2 × 6.283 = <b>7.89 kW</b></li>
</ul>
<p><b>જવાબ: P ≈ 7.89 kW</b> (≈ 7.9 kW).</p>
<p><b>ધ્યાન રાખવાનું:</b> જો centrifugal tension આપેલી હોય તો T<sub>max</sub> = T₁ + T<sub>c</sub>, જ્યાં T<sub>c</sub> = m·v² (m = mass per unit length). અને lap angle degrees માં આપેલો હોય તો radian માં ફેરવવો <b>ફરજિયાત</b> છે — આ જ સૌથી સામાન્ય ભૂલ છે.</p>
"""),

"brake_class": ("Brake નું વર્ગીકરણ (classify brakes)", """
<p><b>1) કાર્ય પ્રમાણે:</b> (a) Service brake (ચાલુ વાહન ધીમું કરવા) (b) Parking/emergency brake (સ્થિર રાખવા).</p>
<p><b>2) રચના પ્રમાણે:</b></p>
<ul>
<li><b>Block / shoe brake</b> — block દબાય (single block, double block).</li>
<li><b>Band brake</b> — band લપેટાય (simple band, differential band).</li>
<li><b>Band & block brake</b> — band પર block.</li>
<li><b>Internal expanding shoe brake</b> — drum ની અંદર shoe.</li>
<li><b>External contracting brake</b> — બહારથી દબાય.</li>
<li><b>Disc brake</b> — disc પર pad.</li>
<li><b>Cone brake</b> — શંકુ સપાટી.</li>
</ul>
<p><b>3) કાર્યકારી માધ્યમ પ્રમાણે:</b> mechanical (lever/cable), hydraulic (oil pressure), pneumatic (air), electromagnetic/eddy current.</p>
<p><b>4) ઉષ્મા-વહન પ્રમાણે:</b> dry brake અને wet (oil-immersed) brake.</p>
<p><b>સામાન્ય સૂત્ર:</b> block/band બંને માટે T = ઘર્ષણબળ × ત્રિજ્યા; band માટે T₁/T₂ = e<sup>μθ</sup>; block માટે T = μ·W·r (એક બાજુ) અથવા 2μWr (બંને બાજુ સપ્રમાણ).</p>
"""),

"cam_terms": ("Cam ની શબ્દાવલિ — Base circle, Cam profile, Lift, Dwell", """
<ul>
<li><b>Base circle:</b> cam ના કેન્દ્રમાંથી દોરાતું સૌથી નાનું વર્તુળ, જે cam profile ને સ્પર્શે — follower જ્યાં સૌથી નીચી સ્થિતિમાં હોય તે અંતર.</li>
<li><b>Cam profile:</b> cam નો બહારનો આકાર (outline). તે નક્કી કરે કે follower કઈ ગતિ (SHM, uniform velocity, UAR, cycloidal) કરશે. Profile દોરવા માટે base circle + lift + ગતિ-નિયમ જોઈએ.</li>
<li><b>Lift (stroke):</b> follower base circle થી જેટલું વધુમાં વધુ ઊપર જાય તે અંતર = cam ના ઊંચા બિંદુ સુધીનું અંતર − base circle radius.</li>
<li><b>Dwell:</b> cam ફરે પણ follower <b>સ્થિર</b> રહે તે કોણીય ગાળો (top dwell / bottom dwell). Dwell દરમિયાન cam નો એ ભાગ base circle નો ચાપ (નીચે) કે lift ના વર્તુળ નો ચાપ (ઉપર) હોય.</li>
</ul>
<p><b>ઉમેરો:</b> <b>Prime circle</b> = roller follower માટે base circle + roller radius (roller ના કેન્દ્રનું વર્તુળ). <b>Pressure angle</b> = follower ની ગતિની દિશા અને common normal વચ્ચેનો કોણ (≤ 30° રાખવો).</p>
"""),

"cam_types": ("Cam અને Follower ના પ્રકારો — એક cam અને follower ની સમજૂતી", """
<p><b>Cam:</b> (1) Radial/disc cam (2) Cylindrical cam (3) End cam (4) Wedge cam (5) Globoidal cam. ગતિ પ્રમાણે: rotating cam, translating cam.</p>
<p><b>Follower:</b> સંપર્ક પ્રમાણે — knife-edge, roller, flat-faced (mushroom), spherical-faced. ગતિ પ્રમાણે — reciprocating, oscillating. લાઇન પ્રમાણે — radial, off-set.</p>
<p><b>સમજૂતી — Radial (disc) cam + knife-edge follower:</b> ગોળ disc જે શાફ્ટ પર ફરે; તેનું profile કેન્દ્રથી જુદા અંતરે હોવાથી follower ઊપર-નીચે થાય. Knife-edge follower નો છેડો ધારદાર હોય: લાભ — સૌથી સરળ, ઓછું વજન, ચોક્કસ ગતિ; ગેરલાભ — ધાર ઝડપથી ઘસાય, ઊંચી ઝડપ/ભાર માટે યોગ્ય નહીં. Roller follower આ જ જગ્યાએ વધુ ટકે.</p>

{{FIG:cam_types}}"""),

"centrifugal_clutch": ("Centrifugal clutch — રચના અને કાર્ય", """
<p><b>રચના:</b> એક outer drum (જે gearbox શાફ્ટ સાથે જોડાયેલો) અને engine શાફ્ટ પર લગાડેલી plate પર <b>sprung shoes</b> (ઘણા ભારે block), જે radial દિશામાં ખસી શકે.</p>
<p><b>કાર્ય:</b> Engine ની ઝડપ વધે ત્યારે shoe પર કેન્દ્રત્યાગી બળ વધે; જ્યારે એ બળ spring ના બળ કરતાં વધે ત્યારે shoe drum સાથે સંપર્કમાં આવે → ઘર્ષણથી ગતિ પસાર થાય. ઝડપ ઘટે તો spring shoe ને પાછી ખેંચે → clutch આપોઆપ છૂટું.</p>
<p><b>ફાયદા:</b> (1) <b>આપોઆપ</b> કામ કરે — pedal જરૂરી નહીં (2) engine ને ઓછી ઝડપે stall થવાથી બચાવે (3) ઓછા ભાગ, સરળ (4) moped/scooter, કેટલાક કાર, ખેતીનાં સાધનોમાં વપરાય.</p>
<p><b>ગેરફાયદા:</b> (1) ઊંચી ઝડપે જ સંપૂર્ણ જોડાય, શરૂઆતમાં slip (2) ઘસારો વધુ, ઉષ્મા (3) ઝડપ પ્રમાણે જ engagement — ચોક્કસ control નહીં. <b>સૂત્ર:</b> સંપર્ક માટે m·ω²·r ≥ spring force; torque T = μ·W·r (દરેક shoe માટે).</p>
"""),

"constrained": ("Completely constrained vs Successfully constrained motion", """
<table class="t"><tr><th>Completely constrained motion</th><th>Successfully constrained motion</th></tr>
<tr><td>ગતિ <b>ફક્ત એક જ</b> રીતે શક્ય — link ની ગોઠવણથી જ</td><td>ગતિ એક કરતાં વધુ રીતે શક્ય, પણ બહારના બળ/ગુરુત્વથી એક જ રીતે થાય</td></tr>
<tr><td>બહારના બળની જરૂર નહીં</td><td>બહારનું બળ (ગુરુત્વ/spring) જરૂરી</td></tr>
<tr><td>ઉદા.: piston અને cylinder (sliding pair), શાફ્ટ અને bearing</td><td>ઉદા.: spring દબાવેલો valve (cam-follower), ગુરુત્વથી બંધ થતો door, foot-step bearing માં શાફ્ટ</td></tr>
<tr><td>Pair ની ભૌમિતિક રચના જ જવાબદાર</td><td>રચના + બહારનું બળ બંને જવાબદાર</td></tr></table>
<p><b>ત્રીજો પ્રકાર — Incompletely (unconstrained) motion:</b> ઘણી ગતિ શક્ય અને કોઈ બળ પણ એક નિશ્ચિત ન કરે — દા.ત. ટેબલ પર પડેલી બોલ (ગમે તે દિશામાં જઈ શકે).</p>
"""),

"fly_vs_gov": ("Flywheel vs Governor — સરખામણી (4 marks)", """
<table class="t"><tr><th>Flywheel</th><th>Governor</th></tr>
<tr><td>Speed ની <b>cycle-to-cycle</b> fluctuation ઘટાડે</td><td><b>Mean speed</b> ને load પ્રમાણે સ્થિર રાખે</td></tr>
<tr><td>દરેક ચક્રમાં energy સંગ્રહે અને આપે</td><td>દરેક ક્ષણે fuel/working fluid નું પ્રમાણ બદલે</td></tr>
<tr><td>Load ના ફેરફાર સાથે સીધો સંબંધ નહીં</td><td>Load બદલાય ત્યારે જ કામ કરે</td></tr>
<tr><td>ભારે, મોટો; engine ની બહાર કે crank shaft પર</td><td>હલકો; spindle પર, throttle સાથે જોડાયેલો</td></tr>
<tr><td>Energy સંગ્રહ = મુખ્ય કામ</td><td>Energy સંગ્રહ નહીં, ફક્ત નિયંત્રણ</td></tr>
<tr><td>ન હોય તો engine ધ્રૂજે, પણ speed સ્થિર રહી શકે</td><td>ન હોય તો load વધતાં engine ધીમું પડે કે બંધ થાય</td></tr></table>
<p>બંને સાથે જ વપરાય: flywheel દરેક ચક્રની અંદરની ધ્રુજારી સંભાળે, governor લાંબા ગાળાની mean speed.</p>

{{FIG:fly_vs_gov}}"""),

"flywheel_types": ("Flywheel ના પ્રકારો અને કાર્ય", """
<p><b>કાર્ય:</b> વધારાની energy kinetic energy રૂપે સંગ્રહવી અને જરૂર પડે ત્યારે આપવી — જેથી speed ની fluctuation ઘટે અને engine સરખી રીતે ચાલે.</p>
<p><b>પ્રકારો:</b></p>
<ul>
<li><b>1) Solid disc type:</b> પાતળું, નાનું flywheel (નાની ઝડપ/નાનું engine) — સરળ, સસ્તું. I = ½mr².</li>
<li><b>2) Rim type (rim + hub + spokes/arms):</b> mass મોટા ભાગે <b>rim</b> માં — એટલે I મોટું (m·r²) અને material બચે. સૌથી સામાન્ય. I ≈ m·r².</li>
<li><b>3) Spoked type:</b> મધ્યમ size — spokes તાણ (tension) ખેંચે.</li>
<li><b>4) Arm type:</b> મોટા flywheel — arms bending/crushing સહે.</li>
<li><b>5) Built-up / bolted type:</b> મોટા flywheel ને ટુકડામાં બનાવી bolt કરાય (transport સરળ).</li>
<li><b>6) High-velocity flywheel (composite/advanced):</b> energy storage માટે (flywheel battery), vacuum માં ઊંચી ઝડપે.</li>
</ul>
<p><b>પસંદગી:</b> જરૂરી I, ઝડપ (rim speed v = πDN/60), material ની σ = ρv² મર્યાદા, જગ્યા અને ખર્ચ પ્રમાણે. ઊંચી v માટે cast iron ને બદલે steel/composite વપરાય.</p>

{{FIG:flywheel_rim}}"""),

"gear_num": ("Compound gear train નું numerical — verified જવાબ", """
<p><b>પેપર 4 (W-2025 OLD) Q.4(b):</b> gear A–F ના દાંત 20, 50, 25, 75, 26, 65; N<sub>A</sub> = 975 rpm. N<sub>F</sub> અને speed ratio શોધો.</p>
<p><b>ઉકેલ:</b> compound train માં ત્રણ જોડ: A-B, C-D, E-F.</p>
<p style="text-align:center">Train value = (T<sub>A</sub>/T<sub>B</sub>) × (T<sub>C</sub>/T<sub>D</sub>) × (T<sub>E</sub>/T<sub>F</sub>)</p>
<p>= (20/50) × (25/75) × (26/65) = 0.4 × 0.3333 × 0.4 = <b>0.05333</b></p>
<p>N<sub>F</sub> = N<sub>A</sub> × TV = 975 × 0.05333 = <b>52 rpm</b></p>
<p>Speed ratio = N<sub>A</sub>/N<sub>F</sub> = 975/52 = <b>18.75</b> (એટલે 18.75 : 1 નું reduction)</p>
<p><b>જવાબ: N<sub>F</sub> = 52 rpm, speed ratio = 18.75.</b></p>
<p><b>ધ્યાન:</b> B અને C એક જ શાફ્ટ પર છે એટલે N<sub>B</sub> = N<sub>C</sub>; એ જ રીતે N<sub>D</sub> = N<sub>E</sub>. Idler હોય તો ફક્ત દિશા બદલાય, ratio નહીં.</p>
"""),

"governor_types": ("Governor ના પ્રકારો અને કાર્ય", """
<p><b>કાર્ય:</b> Load બદલાય ત્યારે engine ની <b>mean speed સ્થિર</b> રાખવી — throttle valve ને નિયંત્રિત કરીને.</p>
<p><b>પ્રકારો:</b></p>
<ul>
<li><b>1) Centrifugal governor</b> (fly-ball):
  <ul>
  <li><b>Watt</b> — સૌથી સરળ, ફક્ત નીચી ઝડપ (h = 895/N²).</li>
  <li><b>Porter</b> — Watt માં ભારે sleeve (dead weight) ઉમેરેલો → વધુ શક્તિ, વધુ sensitiveness.</li>
  <li><b>Proell</b> — બોલ extended arm પર → ઓછા વજનથી મોટું બળ, મોટા engine માટે.</li>
  <li><b>Hartnell</b> — spring loaded (bell crank lever + spring) → ઊંચી ઝડપ, ચોક્કસ નિયંત્રણ; આજે સૌથી વધુ વપરાય.</li>
  <li><b>Pickering / Wilson-Hartnell</b> — સુધારેલા પ્રકાર.</li>
  </ul></li>
<li><b>2) Inertia governor</b> — ફરતા ભાગોના <b>inertia</b> નો ઉપયોગ (ઝડપ બદલાય ત્યારે જ પ્રતિક્રિયા — ઝડપી પણ ઓછી ચોકસાઈ).</li>
</ul>
<p><b>શબ્દાવલિ:</b> height (h), equilibrium speed, mean equilibrium speed, sleeve lift, sensitiveness, stability, isochronism, hunting, governor effort અને power.</p>

{{FIG:porter_governor}}"""),

"hydro": ("Hydrodynamic lubrication નો સિદ્ધાંત (4 marks)", """
<p><b>સિદ્ધાંત:</b> જ્યારે શાફ્ટ (journal) bearing માં ફરે છે, ત્યારે lubricant (તેલ) શાફ્ટની સપાટી સાથે ખેંચાઈને બે સપાટી વચ્ચે <b>પાતળું પટલ (film)</b> બનાવે. શાફ્ટ ની ઝડપ વધતાં તેલ <b>wedge</b> આકારે ભરાય અને દબાણ ઊભું કરે, જેથી શાફ્ટ ઊંચકાઈ જાય — સપાટીઓ સ્પર્શે જ નહીં.</p>
<p><b>જરૂરી શરતો:</b> (1) પૂરતી ઝડપ (2) યોગ્ય viscosity નું તેલ (3) પૂરું તેલ + oil groove (4) appropriate clearance (5) load ≤ bearing ની ક્ષમતા (6) સાફ સપાટી.</p>
<p><b>લાભ:</b> ઘર્ષણાંક ખૂબ ઓછો (0.001–0.01), ઘસારો લગભગ શૂન્ય, ઊંચી ઝડપ, લાંબું આયુષ્ય. <b>ગેરલાભ:</b> શરૂઆત/બંધ કરતી વખતે (ઝડપ ઓછી) film તૂટે, ઓછી ઝડપે કામ ન કરે, ઓઇલ seal જરૂરી.</p>
<p><b>ઉપયોગ:</b> turbine, generator, મોટા motor, engine ના main bearing, Michell thrust bearing. <b>સરખામણી:</b> boundary (thin-film) lubrication માં film પાતળું, સપાટી લગભગ સ્પર્શે, ઘર્ષણ વધુ.</p>
"""),

"kinematic_chain_check": ("Kinematic chain — વ્યાખ્યા અને ગણિતથી ચકાસણી (rectangle/triangle)", """
<p><b>વ્યાખ્યા:</b> જ્યારે link એવી રીતે જોડાય કે પ્રથમ link ની ગતિથી બાકીના બધાની ગતિ <b>constrained</b> થાય, ત્યારે તે kinematic chain. શરત (Kutzbach):</p>
<p style="text-align:center"><b>DOF = 3(l − 1) − 2j − h = 1</b></p>
<p>જ્યાં l = link, j = lower pair, h = higher pair.</p>
<p><b>(1) Rectangle (four bar chain):</b> l = 4, j = 4 (ચારે ખૂણે turning pair), h = 0.</p>
<p>DOF = 3(4−1) − 2×4 − 0 = 9 − 8 = <b>1</b> → <b>હા, kinematic chain છે</b> (four bar chain).</p>
<p><b>(2) Triangle:</b> l = 3, j = 3, h = 0.</p>
<p>DOF = 3(3−1) − 2×3 = 6 − 6 = <b>0</b> → <b>ના, kinematic chain નથી</b> — તે <b>structure</b> (rigid truss) છે; કોઈ સાપેક્ષ ગતિ શક્ય નહીં.</p>
<p><b>ઉમેરો:</b> જો DOF = 1 થી વધુ હોય તો તે <b>unconstrained chain</b>; અને DOF = 1 હોય તો જ તે mechanism બની શકે (એક link fix કરીને).</p>
"""),

"mech_inv": ("Mechanism vs Inversion — તફાવત", """
<table class="t"><tr><th>Mechanism</th><th>Inversion</th></tr>
<tr><td>Kinematic chain માં એક link <b>fixed</b> કરીને બનેલી રચના</td><td>એ જ chain માં <b>બીજો link</b> fix કરવાથી મળતી <b>નવી</b> રચના</td></tr>
<tr><td>એક chain માંથી ઘણા mechanism બની શકે</td><td>એ દરેકને એ chain નું એક <b>inversion</b> કહે છે</td></tr>
<tr><td>ઉદા.: four bar chain માં frame fix → four bar mechanism</td><td>ઉદા.: એ જ chain માં crank fix → beam engine (બીજું inversion)</td></tr>
<tr><td>મુખ્ય મુદ્દો: ગતિનું સંચાર</td><td>મુખ્ય મુદ્દો: fixed link બદલવાથી ગતિનો પ્રકાર બદલાય</td></tr></table>
<p><b>ટૂંકમાં:</b> inversion એ mechanism નો એક પ્રકાર છે — જ્યારે fixed link બદલાય ત્યારે જે નવું mechanism મળે તેને પેલા chain નું inversion કહેવાય. Single slider crank chain ના 4 inversion (engine, Whitworth, oscillating cylinder, bull engine) આ જ વિચાર પર છે.</p>
"""),

"prony": ("Prony brake dynamometer — short note", """
<p><b>રચના:</b> શાફ્ટ પર એક pulley/brake drum. તેના પર બે <b>block (લાકડું)</b> bolt થી દબાવાય; blocks સાથે એક <b>lever</b> જોડાય. Lever ના છેડે <b>weight (W)</b> અને lever ને સંતુલિત રાખવા <b>spring balance</b> (reading S) લગાડાય. Blocks ને ઠંડા રાખવા પાણીની ટાંકી/pipe.</p>
<p><b>કાર્ય:</b> Engine ચાલે ત્યારે drum પર ઘર્ષણથી torque લાગે; lever ને સંતુલિત રાખવા માટે weight/spring balance થી બળ લગાડવું પડે. Torque:</p>
<p style="text-align:center"><b>T = (W − S)·L</b> &nbsp; અને &nbsp; <b>B.P. = 2πNT/60</b></p>
<p>જ્યાં L = lever ની અસરકારક લંબાઈ (શાફ્ટના કેન્દ્ર થી weight સુધી).</p>
<p><b>લાભ:</b> ખૂબ સરળ, સસ્તું, જાતે બનાવી શકાય. <b>ગેરલાભ:</b> (1) block નો ઘસારો અને ઘર્ષણાંક બદલાય → reading અચોક્કસ (2) ઉષ્મા વધુ, ઠંડક જરૂરી (3) લાંબા સમય માટે યોગ્ય નહીં (4) ઊંચી ઝડપે અસ્થિર. <b>ઉપયોગ:</b> નાના engine/motor ની brake power માપવા (lab).</p>
"""),

"rope_adv": ("Rope drive — ફાયદા અને ગેરફાયદા", """
<p><b>ફાયદા:</b> (1) લાંબા centre distance (10 m થી વધુ) માટે યોગ્ય — belt કરતાં પણ વધુ. (2) મોટી શક્તિ પહોંચાડી શકે (અનેક rope સાથે). (3) Rope પોતાના વજનથી groove માં બરાબર બેસે → ઓછું slip. (4) સસ્તું અને સરળ replacement. (5) Rope ને ગમે તે આકારે વાળી શકાય, pulley નાનું રાખી શકાય. (6) આંચકા (shock) સહન કરે.</p>
<p><b>ગેરફાયદા:</b> (1) Belt કરતાં વધુ જગ્યા અને મોટા pulley. (2) Rope ને ઊંડી V-groove જરૂરી (ખર્ચ). (3) ભેજ/તેલથી ફાઇબર rope બગડે. (4) Slip શક્ય → ચોક્કસ ratio નહીં. (5) લુબ્રિકેશન/માંતેનન્સ. (6) ઓછી ઝડપે મોટું તાણ.</p>
<p><b>ઉપયોગ:</b> જૂના mill/કારખાના માં લાંબા અંતરનું power transmission, માઇન hoist, ropeway, crane (wire rope).</p>
"""),

"scotch": ("Scotch yoke mechanism — કાર્ય (sketch સાથે)", """
<p><b>રચના:</b> ફરતો <b>crank</b>, તેના છેડે <b>slider (block)</b>, અને એક <b>yoke</b> જેમાં ઊભી slot છે; yoke આડી ગાઇડમાં સરકે છે.</p>
<p><b>કાર્ય:</b> Crank ફરે → block ઊભી slot માં ઉપર-નીચે સરકે → yoke આડી દિશામાં આગળ-પાછળ જાય. આમ <b>ભ્રમણ ગતિ → સીધી રેખીય ગતિ</b>.</p>
<p><b>ગણિત:</b> x = r·cos θ, v = −r·ω·sin θ, a = −r·ω²·cos θ → સંપૂર્ણ <b>SHM</b> (connecting rod ની oblique ઝાંખી નથી, એટલે slider crank કરતાં વધુ ચોક્કસ).</p>
<p><b>લાભ:</b> (1) ચોક્કસ SHM (2) ઓછા ભાગ (3) સરળ, ઓછું ઘર્ષણ. <b>ગેરલાભ:</b> slot પર ઊંચું બાજુનું દબાણ → ઘસારો; મોટા stroke માટે જગ્યા વધુ. <b>ઉપયોગ:</b> oscillating pump, compressor, valve actuator, કેટલાક engine.</p>
"""),

"vel_fourbar": ("Four bar chain — relative velocity method થી velocity અને acceleration", """
<p><b>રચના:</b> fixed link O₂O₄, crank O₂A (ω₂ જાણીતું), coupler AB, lever O₄B.</p>
<p><b>Velocity diagram ના પગલાં:</b></p>
<ol>
<li>v<sub>A</sub> = ω₂·O₂A; દિશા O₂A ને લંબ. ધ્રુવ <b>o</b> થી <b>oa</b> દોરો (scale પ્રમાણે).</li>
<li>A થી AB ને <b>લંબ</b> રેખા દોરો (B ની દિશા અજ્ઞાત).</li>
<li>o થી O₄B ને <b>લંબ</b> રેખા દોરો (B નો ધરાવાની સાપેક્ષ વેગ).</li>
<li>બંનેના છેદબિંદુ = <b>b</b>. તો ob = v<sub>B</sub>, ab = v<sub>AB</sub> (scale થી).</li>
<li>ω<sub>3</sub> = ab/AB, ω<sub>4</sub> = ob/O₄B.</li>
</ol>
<p><b>Acceleration diagram:</b> ધ્રુવ o′ થી a′ દોરો જેમાં A નો <b>radial</b> ઘટક (O₂A ની દિશામાં, ω₂²·O₂A) અને tangential ઘટક હોય; પછી A′ થી AB ની દિશામાં <b>radial</b> ઘટક v<sub>AB</sub>²/AB લો અને AB ને લંબ રેખા; તે જ રીતે B માટે O₄B ની દિશામાં v<sub>B</sub>²/O₄B અને લંબ રેખા — છેદબિંદુ b′. તો o′b′ = B નો પ્રવેગ, અને α = tangential ઘટક/link.</p>
<p><b>યાદ રાખો:</b> velocity diagram ના vector link ને <b>લંબ</b> હોય; acceleration diagram માં દરેક link માટે <b>radial + tangential</b> બે ઘટક હોય.</p>
"""),

"vib_def": ("કંપનની શબ્દાવલિ — DOF, Cycle, Amplitude, Resonance (4 marks)", """
<ul>
<li><b>Degree of freedom:</b> સિસ્ટમની સ્થિતિ નક્કી કરવા જેટલા સ્વતંત્ર coordinates. એક spring-mass સિસ્ટમ = 1 DOF; બે mass જોડાયેલા = 2 DOF.</li>
<li><b>Cycle:</b> પિંડ mean position થી નીકળી, એક છેડે જઈ, બીજા છેડે જઈ, પાછું mean પર આવીને ફરી એ જ દિશામાં ગતિ શરૂ કરે ત્યાં સુધીની પૂરી ગતિ. એક ચક્ર = 2π radian = 360°.</li>
<li><b>Amplitude:</b> mean position થી મહત્તમ displacement. Peak-to-peak = 2A. Amplitude સમય સાથે ઘટે તો damping છે.</li>
<li><b>Resonance:</b> જ્યારે forcing frequency = natural frequency, ત્યારે amplitude ખૂબ મોટું થાય (સૈદ્ધાંતિક રીતે infinite). તેનાથી મશીન/પુલ તૂટી શકે — એટલે design માં natural frequency થી દૂર ચલાવવું પડે.</li>
<li><b>સંબંધ:</b> f = 1/T, ω = 2πf; free vibration ની natural frequency ω<sub>n</sub> = √(k/m) rad/s.</li>
</ul>
"""),
}

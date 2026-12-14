# -*- coding: utf-8 -*-
# 3-mark topics: topic_key -> (Gujarati title, answer html)
C3 = {

"def_terms": ("મૂળભૂત વ્યાખ્યાઓ — Link, Kinematic Pair, Chain, Mechanism, Machine, Structure", """
<p><b>Link (લિંક):</b> એક કઠણ (rigid) પિંડ (body) જે બે કે તેથી વધુ બિંદુએ બીજા પિંડ સાથે જોડાયેલો હોય અને એક પિંડ પર ગતિ કરે — દા.ત. connecting rod, crank. કઠણ હોવું જરૂરી નથી; પટ્ટો (belt) પણ link ગણાય. Link ને જ ઘણી વાર <i>element</i> કહે છે.</p>
<p><b>Kinematic pair (જોડી):</b> બે link જે એકબીજાના સંપર્કમાં રહીને સાપેક્ષ ગતિ (relative motion) કરે તેમ જોડાયેલા હોય તેને kinematic pair કહે છે — દા.ત. pin joint માં લીવર અને support.</p>
<ul>
<li><b>Lower pair:</b> સંપર્ક <b>surface</b> (ક્ષેત્ર) દ્વારા — દા.ત. sliding pair, turning (revolute) pair, screw pair. દબાણ ઓછું, ઘસારો ઓછો.</li>
<li><b>Higher pair:</b> સંપર્ક <b>point કે line</b> દ્વારા — દા.ત. cam અને follower, બે gear ના દાંત, ball bearing. દબાણ ખૂબ વધુ.</li>
</ul>
<p><b>Kinematic chain (સાંકળ):</b> જ્યારે ઘણા link એવી રીતે જોડાય કે પ્રથમ link ની ગતિથી બાકીના બધા link ની ગતિ <b>constrained</b> (નિશ્ચિત) થઈ જાય, ત્યારે તેને kinematic chain કહે છે. શરત: DOF = 1, એટલે કે Kutzbach સૂત્ર <b>3(l − 1) − 2j − h = 1</b> (l = link, j = lower pair, h = higher pair).</p>
<p><b>Mechanism (મિકેનિઝમ):</b> kinematic chain માંથી એક link ને <b>fixed</b> (સ્થિર) કરવામાં આવે તો જે રચના મળે તે mechanism. દા.ત. four bar chain — એક link fixed કરો તો four bar mechanism. Mechanism માં ફક્ત <b>ગતિ</b> નો અભ્યાસ થાય, force નહીં.</p>
<p><b>Machine (મશીન):</b> જ્યારે mechanism ને એવી રીતે વાપરવામાં આવે કે તે <b>force/power</b> લઈને ઉપયોગી <b>work</b> કરે (અથવા energy નું રૂપાંતર કરે), ત્યારે તે machine કહેવાય — દા.ત. IC engine, lathe, વોશિંગ મશીન. દરેક machine પાછળ mechanism હોય છે, પણ દરેક mechanism machine નથી.</p>
<p><b>Structure (સ્ટ્રક્ચર):</b> એવી રચના જેનાથી ફક્ત <b>force/load</b> પસાર થાય, પણ કોઈ પણ link ની સાપેક્ષ ગતિ શક્ય ન હોય (DOF = 0) — દા.ત. પુલ (bridge), ટ્રસ, ટેબલ. Structure માં ગતિ નથી, એટલે એ mechanism નથી.</p>
<p><b>Kinematics:</b> ગતિનો અભ્યાસ — force/માસ ધ્યાનમાં લીધા વિના ફક્ત displacement, velocity, acceleration. <b>Dynamics:</b> force અને ગતિ બંનેનો સંબંધ (statics + kinetics).</p>
"""),

"vib_def": ("કંપનની શબ્દાવલિ — Frequency, Resonance, Free / Forced vibration, Period, Cycle, DOF, Amplitude", """
<ul>
<li><b>Frequency (આવૃત્તિ, f):</b> એક second માં પૂરા થતા કંપન-ચક્રોની સંખ્યા. એકમ Hz. સંબંધ: <b>f = 1/T</b>, અને કોણીય આવૃત્તિ <b>ω = 2πf = 2π/T</b> rad/s.</li>
<li><b>Period / Time period (T):</b> એક પૂરું કંપન-ચક્ર પૂરું થવા લાગતો સમય (second માં).</li>
<li><b>Cycle (ચક્ર):</b> કંપની પિંડ એક સ્થાનેથી નીકળી, બીજા છેડે જઈ, પાછું આવીને ફરી એ જ દિશામાં એ જ સ્થાને પહોંચે ત્યાં સુધીની <b>પૂરી ગતિ</b> — એક ચક્ર.</li>
<li><b>Amplitude (કંપવિસ્તાર, A):</b> mean (સરેરાશ) સ્થાનથી પિંડ જેટલું <b>વધુમાં વધુ</b> દૂર જાય તે અંતર. Peak-to-peak = 2A.</li>
<li><b>Degree of freedom (સ્વતંત્રતાના અંશ):</b> કોઈ પિંડ/સિસ્ટમની સ્થિતિ (position) સંપૂર્ણ રીતે નક્કી કરવા જેટલા <b>સ્વતંત્ર independent coordinates</b> જોઈએ તેની સંખ્યા. એક સાદું spring-mass કંપન = 1 DOF.</li>
<li><b>Resonance (અનુનાદ):</b> જ્યારે બહારથી લગાડેલી (forcing) આવૃત્તિ સિસ્ટમની <b>natural frequency</b> જેટલી થઈ જાય, ત્યારે amplitude ખૂબ જ મોટું (સૈદ્ધાંતિક રીતે infinite) થઈ જાય — તે સ્થિતિને resonance કહે છે. મશીન/પુલ તૂટવાનું મુખ્ય કારણ આ જ છે.</li>
<li><b>Free vibration:</b> બહારનું કોઈ સતત force ન હોય, ફક્ત શરૂઆતનું disturbance (દબાવીને છોડવું) — પિંડ પોતાની natural frequency પર કંપે.</li>
<li><b>Forced vibration:</b> બહારના સતત આવર્ત (periodic) force ને કારણે થતું કંપન — કંપનની આવૃત્તિ forcing frequency જેટલી થાય.</li>
</ul>
"""),

"cam_types_followers": ("Cam અને Follower ના પ્રકારો (classification)", """
<p><b>Cam ના પ્રકારો:</b></p>
<ul>
<li><b>આકાર પ્રમાણે:</b> (1) Radial / disc cam (2) Cylindrical cam (3) End cam (4) Wedge cam (5) Globoidal cam.</li>
<li><b>ગતિ પ્રમાણે:</b> (1) Translating cam (સીધી લાઇનમાં આગળ-પાછળ) (2) Rotating cam (ફરતો disc).</li>
</ul>
<p><b>Follower ના પ્રકારો:</b></p>
<ul>
<li><b>સંપર્ક (contact) પ્રમાણે:</b> (1) Knife-edge follower (2) Roller follower (3) Flat-faced / mushroom follower (4) Spherical-faced follower.</li>
<li><b>ગતિ પ્રમાણે:</b> (1) Reciprocating (translating) follower (2) Oscillating (rotating) follower.</li>
<li><b>ગતિની લાઇન પ્રમાણે:</b> (1) Radial follower — ગતિ cam ના કેન્દ્રમાંથી પસાર થાય (2) Off-set follower — ગતિની લાઇન કેન્દ્રથી e જેટલી દૂર.</li>
</ul>
<p><b>કોઈ એકની સમજૂતી — Roller follower:</b> follower ના છેડે મુક્ત ફરતો રોલર હોય છે, જે cam ના profile પર <b>rolling contact</b> રાખે છે. લાભ: ઘસારો ખૂબ ઓછો, કારણ કે sliding ને બદલે rolling થાય; ગતિ સરળ અને ઓછા અવાજ સાથે. ગેરલાભ: વજન વધુ અને ઝડપી ગતિમાં રોલર ઊછળી પડવાની (jump) શક્યતા. વપરાય: IC engine valve, automatic lathe, packaging machine.</p>
"""),

"flywheel": ("Flywheel — કાર્ય, પ્રકારો, અને Governor સાથેની સરખામણી", """
<p><b>કાર્ય (function):</b> Flywheel એ એક જડ (heavy) ફરતું ચક્ર છે જે <b>energy સંગ્રહ</b> કરે છે. જ્યારે engine ને power stroke માં વધારે energy મળે ત્યારે flywheel ની speed વધે અને વધારાની energy <b>kinetic energy</b> રૂપે સંગ્રહાય; જ્યારે (intake/compression/exhaust માં) energy ઓછી મળે ત્યારે flywheel પોતાની energy આપીને speed ઘટતી અટકાવે. પરિણામ: <b>turning moment અને speed ની fluctuation ઘટે</b>, engine સરખી રીતે ચાલે, અને short-duration high load (દા.ત. punch press) ઝીલી શકે.</p>
<p><b>પ્રકારો:</b> (1) Rim type / solid disc type (2) Spoked type (3) Arm type (4) Built-up (bolted) type — જ્યાં ભારે rim અને પાતળા spokes/arms હોય. મોટા flywheel માટે rim type વપરાય કારણ કે mass મોટા radius પર રાખવાથી I = mk² વધે અને energy સંગ્રહ વધે.</p>
<p><b>Flywheel vs Governor:</b></p>
<table class="t"><tr><th>Flywheel</th><th>Governor</th></tr>
<tr><td>Speed ની <b>cycle-to-cycle fluctuation</b> ઘટાડે</td><td><b>Mean speed</b> ને load પ્રમાણે સ્થિર રાખે</td></tr>
<tr><td>દરેક ચક્રમાં energy સંગ્રહે/આપે</td><td>દરેક ક્ષણે fuel/working fluid નું પ્રમાણ નિયંત્રિત કરે</td></tr>
<tr><td>Load ના ફેરફાર સાથે સીધો સંબંધ નહીં</td><td>Load વધે-ઘટે તો જ કામ કરે</td></tr>
<tr><td>ભારે, મોટો; engine ની બહાર/શાફ્ટ પર</td><td>હલકો, નાનો; spindle પર લગાડેલો</td></tr>
<tr><td>Energy સંગ્રહ = flywheel નું કામ</td><td>Energy સંગ્રહ નહીં, ફક્ત નિયંત્રણ</td></tr></table>
<p><b>મુખ્ય સૂત્રો:</b> ΔE = I·ω²·C<sub>s</sub> (speed fluctuation), I = m·k², અને rim માટે v = πDN/60.</p>

{{FIG:flywheel_rim}}"""),

"tmd": ("Turning Moment Diagram (TMD) — ઉપયોગ અને four-stroke engine નો TMD", """
<p><b>ઉપયોગ (use):</b> Turning moment (crank effort) ને crank angle સામે દોરેલો આલેખ = TMD (કે crank-effort diagram). તેના ઉપયોગ:</p>
<ul>
<li>એક ચક્રમાં <b>કેટલી energy</b> મળે છે તે આલેખના <b>ક્ષેત્રફળ</b> પરથી મળે (ક્ષેત્રફળ = work done).</li>
<li>Mean torque ની લાઇન દોરીને <b>maximum fluctuation of energy (ΔE)</b> = mean line ઉપરના અને નીચેના ક્ષેત્રફળનો તફાવત શોધાય.</li>
<li>એ ΔE પરથી <b>flywheel નું mass/આકાર (I)</b> નક્કી થાય.</li>
<li>Engine ના કયા ભાગમાં torque વધુ છે અને ક્યાં ઓછું છે તે ખબર પડે; એટલે <b>flywheel ની જરૂરિયાત</b> અને <b>balancing</b> સમજાય.</li>
</ul>
<p><b>Four-stroke I.C. engine નો TMD (ek cylinder):</b> કુલ 4 stroke = 2 revolution = 720° crank rotation.</p>
<ul>
<li><b>Suction (0°–180°):</b> torque થોડું ઋણાત્મક (નાનું) — પિસ્ટન ખેંચવું પડે.</li>
<li><b>Compression (180°–360°):</b> torque ઋણાત્મક, ક્રમશઃ વધતું (gas નું દબાણ વિરોધ કરે).</li>
<li><b>Expansion / power stroke (360°–540°):</b> <b>મોટું ધન torque</b> — આ જ મુખ્ય energy આપે છે (આલેખમાં ઊંચો શિખર).</li>
<li><b>Exhaust (540°–720°):</b> ફરી નાનું ઋણ torque.</li>
</ul>
<p>એટલે આલેખમાં એક <b>મોટો ધન શિખર</b> અને ત્રણ નાના ઋણ ભાગ દેખાય; mean torque ની લાઇન (કુલ ક્ષેત્રફળ/720°) દોરતાં ખબર પડે કે energy ફક્ત power stroke માં જ વધારે મળે છે — એટલે <b>flywheel જરૂરી</b>. Multi-cylinder engine માં શિખરો એકબીજા પર ચઢી જાય, એટલે fluctuation ઓછી થાય.</p>
"""),

"gear_terms": ("Gear ની શબ્દાવલિ — Pitch circle, PCD, Module, Circular pitch, Pitch point", """
<ul>
<li><b>Pitch circle (પિચ વર્તુળ):</b> બે gear જે વર્તુળ પર એકબીજાને સ્પર્શીને rolling થાય તેવું કાલ્પનિક વર્તુળ. તેના પર દાંતની જાડાઈ = ખાલી જગ્યા.</li>
<li><b>Pitch circle diameter (PCD, d):</b> pitch circle નો વ્યાસ — gear નું અસરકારક (effective) માપ. ગણતરીમાં આ જ વપરાય: d = m·T.</li>
<li><b>Module (m):</b> pitch circle diameter અને દાંતની સંખ્યાનો ગુણોત્તર — <b>m = d/T</b> (mm માં). બે gear સાથે મેશ થવા બંનેનો module <b>સરખો</b> હોવો જરૂરી.</li>
<li><b>Circular pitch (p<sub>c</sub>):</b> pitch circle પર એક દાંતના centre થી પડોશી દાંતના centre સુધીનું અંતર — <b>p<sub>c</sub> = πd/T = πm</b>.</li>
<li><b>Diametral pitch (P):</b> P = T/d = 1/m (જ્યાં inch વપરાય ત્યાં).</li>
<li><b>Pitch point:</b> બે gear ના pitch circle જ્યાં સ્પર્શે તે બિંદુ — ત્યાં સાપેક્ષ વેગ શૂન્ય (pure rolling).</li>
<li><b>Velocity ratio:</b> N₂/N₁ = T₁/T₂ = d₁/d₂.</li>
</ul>
<p><b>ઉદાહરણ:</b> T = 40 દાંત, d = 200 mm → m = 200/40 = <b>5 mm</b>, p<sub>c</sub> = π×5 = <b>15.71 mm</b>.</p>
"""),

"gear_train_cmp": ("Simple / Compound / Reverted gear train — તફાવત (sketches સાથે)", """
<table class="t"><tr><th>Simple gear train</th><th>Compound gear train</th><th>Reverted gear train</th></tr>
<tr><td>દરેક શાફ્ટ પર <b>એક જ</b> gear; બધા gear સીધા મેશ.</td><td>એક શાફ્ટ પર <b>બે કે વધુ</b> gear એકસાથે ફરે (compound).</td><td>Compound train નો ખાસ કિસ્સો: પ્રથમ અને છેલ્લો gear <b>એક જ શાફ્ટ પર coaxial</b>.</td></tr>
<tr><td>Train value = ± T<sub>driver</sub>/T<sub>driven</sub> (એક જ જોડ).</td><td>TV = (T₁/T₂)·(T₃/T₄)·…</td><td>TV = (T₁/T₂)·(T₃/T₄); અને r₁ + r₂ = r₃ + r₄ (કે T₁+T₂ = T₃+T₄ જો module સરખો).</td></tr>
<tr><td>મોટું speed reduction મળે નહીં; જગ્યા વધુ.</td><td>મોટું reduction થોડી જગ્યામાં.</td><td>Input-output એક જ લાઇનમાં (coaxial) — દા.ત. lathe back gear, clock.</td></tr>
<tr><td>Idler ઉમેરીને દિશા બદલાય, ratio નહીં.</td><td>Intermediate gears ratio નક્કી કરે.</td><td>જગ્યા બચે, પણ બંને જોડના centre distance સરખા રાખવા પડે.</td></tr></table>
<p><b>યાદ રાખો:</b> compound/reverted માં <b>દરેક શાફ્ટ પરના gear ની speed સરખી</b> હોય (કારણ કે એક જ શાફ્ટ), એટલે N₂ = N₃, N₄ = N₅ … — આ જ ગણતરીની કી છે.</p>
"""),

"slip": ("Belt drive માં Slip — વ્યાખ્યા, કારણ અને velocity ratio પર અસર", """
<p><b>વ્યાખ્યા:</b> જ્યારે પટ્ટો (belt) pulley પર પૂરતું ઘર્ષણ ન હોવાથી તેની સાથે <b>સરકી</b> જાય (પટ્ટાની ઝડપ pulley ની પરિધીય ઝડપ કરતાં ઓછી થાય), ત્યારે તેને slip કહે છે. Slip ને ટકામાં માપવામાં આવે: S% = (v<sub>belt</sub> − v<sub>pulley</sub>)/v<sub>pulley</sub> × 100.</p>
<p><b>કારણો:</b> ઓછું તાણ (initial tension ઓછું), ઓછો ઘર્ષણાંક μ, વધુ load, પટ્ટાની ઢીલ, તેલ/ભીનાશ, નાનું arc of contact.</p>
<p><b>Velocity ratio પર અસર:</b> આદર્શ સ્થિતિમાં N₂/N₁ = d₁/d₂. Slip આવતાં driven pulley ની speed ઘટે:</p>
<p style="text-align:center"><b>N₂/N₁ = (d₁/d₂) × [1 − (S₁ + S₂)/100]</b></p>
<p>જ્યાં S₁ = પટ્ટાનો driver પરનો slip, S₂ = driven પરનો slip. એટલે slip વધે તો <b>power transmission ઘટે, speed ગુમાવાય અને belt ગરમ થાય</b>. ઉપાય: યોગ્ય initial tension, પટ્ટો સૂકો રાખવો, friction નું coating (belt dressing), મોટું arc of contact (idler pulley).</p>
<p><b>Creep:</b> slip થી અલગ — belt ના material ના elastic stretch ને કારણે belt ના એક ભાગમાં તાણ બદલાતાં સૂક્ષ્મ સરકવું તે creep; તે પણ speed loss કરે (સામાન્ય રીતે 1–2%).</p>
"""),

"governor": ("Governor — Watt / Proell / Hartnell ની રચના અને કાર્ય", """
<p><b>સિદ્ધાંત:</b> governor ની ફરતી લોલક-બોલ (fly-ball) પર કેન્દ્રત્યાગી બળ લાગે; speed વધે તો બોલ ઉપર ઊઠે અને sleeve ઉપર જાય — જે throttle valve ને ઓછું ખોલે, એટલે engine ની speed ઘટે. Speed ઘટે તો ઊલટું. આમ <b>mean speed સ્થિર</b> રહે.</p>
<p><b>1) Watt governor:</b> બે બોલ, દરેક spindle પરના બે હાથ (upper+lower) થી જોડાયેલા; upper arm spindle પર, lower arm sleeve પર.બોલની ઊંચાઈ h = g/ω². ગેરલાભ: ફક્ત નીચી speed (60–80 rpm) માટે, બોલનું mass વધાર્યે ઝાડી (sensitiveness) નહીં વધે.</p>
<p><b>2) Porter governor:</b> Watt માં spindle પર <b>ભારે sleeve (dead weight)</b> ઉમેરેલો — વધુ speed અને વધુ શક્તિ માટે. સૂત્ર: h = (mg + Mg/2)(1 + q)/mω² જેવું; dead weight ને કારણે sensitiveness વધે.</p>
<p><b>3) Proell governor:</b> બોલ <b>બે arm ના વચ્ચે લંબાવેલા</b> (extended arm) પર લગાડેલા હોય — એટલે ઓછા બોલ-વજનથી મોટું કેન્દ્રત્યાગી બળ મળે; મોટા engine માટે યોગ્ય, સીધી લાઇનમાં lift મળે.</p>
<p><b>4) Hartnell governor (spring loaded):</b> બે બોલ, દરેક bell-crank lever થી sleeve સાથે; sleeve પર <b>spring</b> લગાડેલો. Speed વધે → બોલ બહાર જાય → lever થી sleeve નીચે દબાય → spring દબાય → આગળની ગતિ અટકે. સૂત્ર: F<sub>c</sub>·r = (W + S)·x/y પ્રકારનું સંતુલન; stiffness પ્રમાણે સંવેદનશીલતા નક્કી થાય. આધુનિક engine માં સૌથી વધુ વપરાય.</p>
"""),

"vib_cause": ("કંપનનાં કારણો અને તે ઘટાડવાના ઉપાયો", """
<p><b>કારણો (causes):</b></p>
<ul>
<li><b>Unbalance (અસંતુલન):</b> ફરતા ભાગોનું ગુરુત્વકેન્દ્ર ભ્રમણાક્ષ (axis) પર ન હોવું — કેન્દ્રત્યાગી બળ ઊભું થાય.</li>
<li><b>Reciprocating parts નું inertia:</b> પિસ્ટન-connecting rod ની આગળ-પાછળની ગતિ.</li>
<li><b>ખામીયુક્ત (defective) parts:</b> વળેલી શાફ્ટ, ઘસાયેલા bearing, gear માં backlash/ખામી.</li>
<li><b>અચાનક આંચકા (shocks):</b> forging hammer, punch press, ખરાબ રસ્તા.</li>
<li><b>ઘર્ષણ (friction) અને લુબ્રિકેશનનો અભાવ:</b> ધીમે-ધીમેવાળું કંપન.</li>
<li><b>બહારનું forcing:</b> engine ના ધબકારા, પવન, ભૂકંપ; અને natural frequency સાથે મેળ ખાતાં <b>resonance</b>.</li>
<li><b>Elastic/બાંધકામની નબળાઈ:</b> પાતળી શાફ્ટ, નબળો foundation.</li>
</ul>
<p><b>ઉપાય (remedies):</b> (1) ફરતા અને આગળ-પાછળ જતા ભાગોનું <b>balancing</b> (static + dynamic). (2) <b>Vibration isolators</b> — rubber/spring mounting. (3) <b>Dynamic absorber / tuned mass damper</b> લગાડવો જેથી resonance ટળે. (4) શાફ્ટ મજબૂત (rigid) કરવી, critical speed થી દૂર ચલાવવું. (5) સારું lubrication અને સમયસર maintenance. (6) Damping વધારવું (friction/dashpot damper). (7) Flywheel અને સારો foundation.</p>
"""),

"trammel": ("Elliptical Trammel (double slider crank chain નું inversion)", """
<p><b>રચના:</b> એક લંબચોરસ ફ્રેમમાં બે પરસ્પર <b>લંબ ગાઇડ (slots)</b> કાપેલી હોય. એક સળિયો (crank/bar) AB લો; તેના બે છેડે sliders A અને B લગાડો — A આડી slot માં અને B ઊભી slot માં સરકે. સળિયા પર કોઈ બિંદુ P (દા.ત. મધ્યબિંદુ) લેવામાં આવે.</p>
<p><b>કાર્ય:</b> સળિયો ફરે ત્યારે A અને B અનુક્રમે આડી-ઊભી દિશામાં સરકે, અને સળિયા પરનું બિંદુ P <b>અંડાકાર (ellipse)</b> માર્ગ દોરે. સાબિતી: જો P ના coordinates (x, y) હોય અને PA = a, PB = b હોય, તો</p>
<p style="text-align:center"><b>x²/a² + y²/b² = 1</b></p>
<p>જે ellipse નું સમીકરણ છે. જો P સળિયાના મધ્યમાં હોય (a = b), તો માર્ગ <b>વર્તુળ</b> બને.</p>
<p><b>ઉપયોગ:</b> ellipse/વર્તુળ દોરવાના instrument (ellipsograph), અને કેટલાક દાખલામાં બે બિંદુ વચ્ચે ellipse માર્ગ બનાવવા. Double slider crank chain ના ત્રણ inversions: (1) Elliptical trammel (2) Scotch yoke (3) Oldham coupling.</p>
"""),

"brake_vs_dyn": ("Brake vs Dynamometer — તફાવત", """
<table class="t"><tr><th>Brake (બ્રેક)</th><th>Dynamometer (ડાયનામોમીટર)</th></tr>
<tr><td>ગતિને <b>અટકાવવા/ધીમી કરવા</b> વપરાય (energy નો નાશ કરે)</td><td>શાફ્ટ ના <b>torque અને power માપવા</b> વપરાય</td></tr>
<tr><td>ઉપયોગી energy ઉત્પન્ન નથી થતી — ઘર્ષણથી ઉષ્મા બને</td><td>માપન એ જ કામ; power = 2πNT/60</td></tr>
<tr><td>વાહન, લિફ્ટ, crane, મશીન ટૂલ માં લગાડાય</td><td>Lab/test bench પર engine, motor, pump ને લગાડાય</td></tr>
<tr><td>બ્રેક લગાડવાથી શાફ્ટ ધીમો થાય/અટકે</td><td>શાફ્ટ પર જાણીતું (known) load લગાડીને torque માપાય</td></tr>
<tr><td>પ્રકાર: block, band, internal expanding shoe, disc</td><td>પ્રકાર: Prony brake, rope brake, band brake, eddy-current, hydraulic, transmission (torsion) dynamometer</td></tr></table>
<p><b>ટૂંકમાં:</b> બંનેમાં ઘર્ષણથી energy શોષાય છે, પણ <b>brake નો હેતુ રોકવાનો</b> છે અને <b>dynamometer નો હેતુ માપવાનો</b>. એટલે જ Prony brake જેવું જ ઉપકરણ lab માં dynamometer તરીકે વપરાય છે.</p>
"""),

"cam_terms": ("Cam ની શબ્દાવલિ — Base circle, Pitch point, Pressure angle, Prime circle, Lift, Dwell", """
<ul>
<li><b>Base circle:</b> સૌથી નાનું વર્તુળ જે cam ના કેન્દ્રમાંથી દોરતાં cam નું profile તેને સ્પર્શે (કે તેની બહાર જ રહે). Knife-edge follower માટે આ જ સંદર્ભ વર્તુળ.</li>
<li><b>Prime circle:</b> roller follower ના કિસ્સામાં — cam ના કેન્દ્રથી roller ના <b>કેન્દ્ર</b> સુધીના સૌથી નાના અંતરે દોરેલું વર્તુળ (base circle + roller radius જેટલું).</li>
<li><b>Pitch point:</b> cam અને follower વચ્ચેના સંપર્ક બિંદુએ દોરેલા સામાન્ય (common normal) અને centres ની લાઇન છેદે તે બિંદુ — ત્યાં સાપેક્ષ ગતિ શૂન્ય, ફક્ત rolling.</li>
<li><b>Pressure angle (α):</b> follower ની ગતિની દિશા અને cam profile ના સંપર્ક બિંદુ પરના common normal વચ્ચેનો કોણ. α નાનું હોય તો સારું (સામાન્ય રીતે ≤ 30°), નહીં તો follower જામ (jam) થાય.</li>
<li><b>Lift (stroke):</b> follower જેટલું વધુમાં વધુ ઊપર જાય તે અંતર — base circle થી cam ના ઊંચા ભાગ સુધીનું અંતર.</li>
<li><b>Dwell:</b> cam ફરે પણ follower <b>સ્થિર</b> રહે તે કોણીય ગાળો (ઉપરનો dwell / નીચેનો dwell).</li>
<li><b>Cam profile:</b> cam નો આકાર (outline) — જે follower ને મનગમતી ગતિ (SHM, uniform velocity, uniform acceleration) આપે તે રીતે દોરાય.</li>
</ul>
"""),

"brake_types": ("Brake — વ્યાખ્યા, કાર્ય અને પ્રકારો", """
<p><b>વ્યાખ્યા:</b> જે ઉપકરણ ઘર્ષણ (friction) ની મદદથી ફરતા ભાગની ગતિ ધીમી કરે, અટકાવે કે તેને સ્થિર રાખે, તેને <b>brake</b> કહે છે. Brake માં ગતિ-ઊર્જા ઘર્ષણથી <b>ઉષ્મા</b> રૂપે વિખેરાય છે.</p>
<p><b>પ્રકારો:</b></p>
<ul>
<li><b>Block / shoe brake:</b> ફરતા drum (કે wheel) પર block દબાવાય — દા.ત. railway brake, cycle brake.</li>
<li><b>Band brake:</b> લવચીક પટ્ટો drum પર લપેટાય — સરળ, સસ્તું; ઊંચું torque.</li>
<li><b>Band & block brake:</b> પટ્ટા પર લાકડાના block — ઘર્ષણ વધુ, ઘસારો ઓછો.</li>
<li><b>Differential band brake:</b> પટ્ટાના બંને છેડા lever પર જુદી બાજુએ — self-energising, ઓછા બળથી મોટું braking.</li>
<li><b>Internal expanding shoe brake:</b> drum ની અંદર shoe ફેલાય — વાહનના rear wheel માં સામાન્ય.</li>
<li><b>Disc brake:</b> ફરતી disc પર pad દબાય — આધુનિક કાર/બાઇક, ઉત્તમ ઉષ્મા-વિસર્જન.</li>
<li><b>Cone brake:</b> શંકુ આકારની સપાટી — ઓછા બળે મોટું torque (હવે ભાગ્યે જ).</li>
<li><b>Eddy current / magnetic brake:</b> ચુંબકીય ક્ષેત્રથી (ઘર્ષણ વગર) — dynamometer માં.</li>
</ul>
<p><b>મુખ્ય સૂત્ર:</b> braking torque T = μ·W·r (block brake, એક બાજુ), band brake માટે T = (T₁ − T₂)·r જ્યાં T₁/T₂ = e<sup>μθ</sup>.</p>

{{FIG:brake_block}}
{{FIG:brake_internal}}
{{FIG:brake_band}}"""),

"cam_function": ("Cam — કાર્ય અને ઘટકો (components)", """
<p><b>કાર્ય:</b> Cam એ એવો ભ્રમણ કરતો (કે આગળ-પાછળ જતો) ભાગ છે, જેનાથી <b>ફરતી ગતિને follower ની ઇચ્છિત ગતિમાં</b> (સીધી લાઇનમાં ઊપર-નીચે કે oscillating) ફેરવી શકાય. Cam નો આકાર ગમે તે ગતિ-નિયમ (SHM, uniform velocity, uniform acceleration, cycloidal) આપવા માટે ઘડી શકાય — એટલે તે <b>programmable ગતિ</b> આપે છે.</p>
<p><b>ઘટકો:</b></p>
<ul>
<li><b>Cam</b> — ફરતો/સરકતો ડ્રાઇવિંગ ભાગ (disc, cylindrical, wedge).</li>
<li><b>Follower</b> — cam ના સંપર્કમાં રહી ગતિ કરતો ભાગ (knife-edge, roller, flat-faced).</li>
<li><b>Follower rod / stem + guide</b> — follower ને સીધી દિશામાં દોરે.</li>
<li><b>Spring (return spring)</b> — follower ને કાયમ cam ના સંપર્કમાં રાખે.</li>
<li><b>Cam shaft</b> — cam ને ફેરવે (engine માં crank થી ચાલે).</li>
<li><b>Roller (જો હોય)</b> — ઘર્ષણ ઘટાડે.</li>
</ul>
<p><b>ઉપયોગ:</b> IC engine ના valve, automatic lathe, textile machine, printing press, packaging machine.</p>
"""),

"pt_class": ("Mechanical power transmission નું classification", """
<p><b>વ્યાખ્યા:</b> એક સ્થળેથી બીજા સ્થળે <b>યાંત્રિક શક્તિ (power)</b> પહોંચાડવાની રીતોને mechanical power transmission કહે છે.</p>
<p><b>Classification:</b></p>
<ul>
<li><b>1. Belt drive</b> — flat belt, V-belt, circular/rope belt; open, crossed, stepped (cone pulley), fast & loose pulley, quarter-turn.</li>
<li><b>2. Rope drive</b> — fibre rope, wire rope (ઊંચી શક્તિ, લાંબા અંતર).</li>
<li><b>3. Chain drive</b> — roller chain, silent chain (ચોક્કસ velocity ratio, ટૂંકા-મધ્યમ અંતર).</li>
<li><b>4. Gear drive</b> — spur, helical, bevel, worm, rack & pinion; simple, compound, reverted, epicyclic gear train.</li>
<li><b>5. Friction drive</b> — friction wheel/clutch (slip શક્ય, ઓછું torque).</li>
<li><b>6. Coupling / shaft drive</b> — rigid, flexible coupling દ્વારા સીધું.</li>
</ul>
<p><b>પસંદગીના માપદંડ:</b> અંતર (centre distance), જરૂરી power, speed ratio ની ચોકસાઈ, જગ્યા, ઘસારો, ખર્ચ, slip સહન થાય કે નહીં.</p>
"""),

"balancing_need": ("Balancing — જરૂરિયાત, Static vs Dynamic, અને unbalance ની અસર", """
<p><b>જરૂરિયાત (need):</b> ફરતા ભાગનું ગુરુત્વકેન્દ્ર ભ્રમણાક્ષ પર ન હોય તો કેન્દ્રત્યાગી બળ F = m·ω²·r ઊભું થાય, જે bearing અને foundation પર ધ્રુજારી (vibration) નાખે. તેને દૂર કરવા <b>balancing</b> કરવું પડે.</p>
<p><b>Unbalance ની અસર:</b> (1) vibration અને અવાજ (2) bearing/pulley પર અસમાન ઘસારો (3) શાફ્ટ વળી જવી કે તૂટવી (4) foundation ને નુકસાન (5) મશીનની ચોકસાઈ અને આયુ ઘટે (6) fatigue failure.</p>
<p><b>Static balancing:</b> જ્યારે બધા mass <b>એક જ plane</b> (કે એક જ સપાટી) માં ફરે ત્યારે કુલ કેન્દ્રત્યાગી બળ શૂન્ય કરવું પૂરતું છે — એટલે Σ(m·r) = 0, બળ અને કોણ બંને સંતુલિત. આ સ્થિતિમાં શાફ્ટ સ્થિર રહે તો પણ કોઈ position પર ફરે નહીં (કોઈ couple નથી).</p>
<p><b>Dynamic balancing:</b> જ્યારે mass <b>જુદા જુદા planes</b> માં ફરે ત્યારે બળ સાથે <b>couple</b> પણ ઊભું થાય. એટલે બે શરત પૂરી કરવી પડે: (i) Σ(m·r) = 0 અને (ii) Σ(m·r·x) = 0 (કોઈપણ reference plane લઈને). Dynamic balance હોય તો static balance આપોઆપ હોય, પણ ઊલટું નહીં.</p>
"""),

"oldham": ("Oldham Coupling (double slider crank નું inversion)", """
<p><b>રચના:</b> બે સમાંતર (parallel) શાફ્ટ, જેમના છેડે flange લાગેલા. વચ્ચે એક <b>ત્રીજી disc (intermediate piece)</b> હોય, જેની બંને સપાટી પર પરસ્પર <b>લંબ</b> દિશામાં કાટ (slot/tenon) હોય. એક બાજુનો tenon ડાબા flange ના slot માં અને બીજી બાજુનો tenon જમણા flange ના slot માં ફસાયેલો હોય.</p>
<p><b>કાર્ય:</b> ડ્રાઇવિંગ શાફ્ટ ફરે ત્યારે disc એક દિશામાં સરકે અને બીજી દિશામાં ફરે — પરિણામે driven શાફ્ટ <b>સરખી કોણીય ઝડપે</b> (same speed) ફરે, ભલે શાફ્ટ સમાંતર હોય અને થોડા offset માં હોય.</p>
<p><b>લાભ:</b> (1) સમાંતર શાફ્ટને offset સાથે જોડે (2) ફરતી વખતે પણ offset સહે (3) સરખું velocity ratio (4) સસ્તું અને સરળ. <b>ગેરલાભ:</b> slot માં sliding હોવાથી ઘસારો, ઊંચી speed માટે યોગ્ય નહીં, વધુ જગ્યા.</p>
<p><b>ઉપયોગ:</b> લેથ, milling machine, વીજ મોટર અને ગિયરબોક્સ વચ્ચે.</p>
"""),

"friction": ("Friction — વ્યાખ્યા, ફાયદા અને ગેરફાયદા", """
<p><b>વ્યાખ્યા:</b> જ્યારે એક પિંડ બીજા પિંડ પર સંપર્કમાં રહીને ગતિ કરવા (કે ગતિ કરવાનો પ્રયત્ન કરવા) માંગે ત્યારે સંપર્ક સપાટી પર ગતિની વિરુદ્ધ દિશામાં જે <b>પ્રતિકારક બળ</b> લાગે તેને friction કહે છે. સૂત્ર: <b>F = μ·N</b> (μ = ઘર્ષણાંક, N = લંબ પ્રતિક્રિયા).</p>
<p><b>પ્રકાર:</b> static (સ્થિર), dynamic/kinetic (ગતિમાન), sliding (સરકતું), rolling (ફરતું — ખૂબ ઓછું), અને fluid friction.</p>
<p><b>ફાયદા:</b></p>
<ul>
<li>ચાલવું, વાહન ચાલવું — ટાયર અને રસ્તા વચ્ચે friction જરૂરી.</li>
<li>Belt, clutch, brake, gear, nut-bolt — બધું friction પર ચાલે.</li>
<li>જોડાણ (joint) અને grip મળે; નટ-બોલ્ટ ઢીલા ન થાય.</li>
<li>Friction welding, polishing, grinding જેવી પ્રક્રિયાઓ.</li>
</ul>
<p><b>ગેરફાયદા:</b></p>
<ul>
<li>Power loss (heat રૂપે) → efficiency ઘટે.</li>
<li>ઘસારો (wear) → ભાગ થોડા સમયમાં ખરાબ થાય, replacement ખર્ચ.</li>
<li>ઉષ્મા → bearing ગરમ, seizure નું જોખમ.</li>
<li>અવાજ અને vibration; precision ઘટે.</li>
<li>વધુ શક્તિ (motor size) ની જરૂર પડે.</li>
</ul>
<p>ઉપાય: lubrication, યોગ્ય material, surface finish, ball/roller bearing વાપરવા.</p>

{{FIG:friction_block}}"""),

"gear_class": ("Gear નું classification (વર્ગીકરણ)", """
<ul>
<li><b>1. શાફ્ટની સ્થિતિ પ્રમાણે:</b>
  <ul><li><b>Parallel shafts:</b> spur gear (સીધા દાંત), helical gear (તિરછા દાંત), double helical/herringbone.</li>
  <li><b>Intersecting shafts:</b> bevel gear (સીધા, spiral, zerol), mitre gear (સરખા દાંત).</li>
  <li><b>Non-intersecting (skew) shafts:</b> worm & worm wheel, hypoid gear.</li></ul></li>
<li><b>2. દાંતની ગોઠવણ પ્રમાણે:</b> external gear, internal gear.</li>
<li><b>3. Velocity ratio પ્રમાણે:</b> (a) સરખી ઝડપ — 1:1 (b) ધીમું/reduction gear (c) ઝડપ વધારવાનું — speed multiplier.</li>
<li><b>4. ગતિ પ્રમાણે:</b> (a) Rack & pinion — ફરતી ગતિ ↔ સીધી લાઇન ગતિ (b) Worm gear — મોટું reduction, self-locking.</li>
<li><b>5. વપરાશ પ્રમાણે:</b> spur (સામાન્ય), helical (શાંત, ઝડપી), bevel (90°), worm (મોટું ratio), gear train (simple/compound/reverted/epicyclic).</li>
</ul>
<p><b>યાદ રાખો:</b> spur — સરળ, સસ્તું, ઓછા speed માટે; helical — શાંત ચાલે, વધુ ભાર ઊંચકે (axial thrust રહે); bevel — 90° દિશા ફેરવે; worm — 50:1 સુધીનું reduction એક જ step માં.</p>
"""),

"inv_sscm": ("Single slider crank chain — inversions (ચારે ચાર)", """
<p>Single slider crank chain ના ચાર link: crank (1), connecting rod (2), slider (3), fixed guide (4). દરેક વારા એક link fix કરવાથી ચાર inversion મળે:</p>
<ul>
<li><b>1) પ્રથમ inversion (fixed = frame/guide):</b> <b>Reciprocating engine mechanism</b> (પિસ્ટન-ક્રેન્ક) અને <b>reciprocating pump</b> — crank નું ભ્રમણ → slider ની સીધી ગતિ.</li>
<li><b>2) બીજું inversion (fixed = crank):</b> <b>Whitworth quick return mechanism</b> (slotted lever) અને <b>rotary IC engine</b> — ધીમો cutting stroke, ઝડપી return stroke.</li>
<li><b>3) ત્રીજું inversion (fixed = connecting rod):</b> <b>Oscillating cylinder engine</b> અને <b>crank & slotted lever mechanism</b>.</li>
<li><b>4) ચોથું inversion (fixed = slider):</b> <b>Bull engine (પંપ)</b> અને <b>hand pump</b> — cylinder સ્થિર, પિસ્ટન સાથે...</li>
</ul>
<p><b>કોઈ એકની સમજૂતી — Reciprocating engine:</b> frame સ્થિર; crank OA ફરે; connecting rod AB પિસ્ટન B ને દોરે; પિસ્ટન cylinder માં સીધી લાઇનમાં આગળ-પાછળ જાય. આ જ રચના pump માં ઊલટી કામ કરે (slider ને ચલાવીને crank ફેરવવું).</p>
"""),

"beam_engine": ("Beam engine (four bar chain નું inversion) — sketch સાથે", """
<p><b>રચના:</b> એક મોટો <b>beam</b> (લીવર) જે તેના મધ્યબિંદુએ (કે મધ્યની નજીક) ફરે છે. Beam ના એક છેડે <b>connecting rod + crank</b> જોડાયેલા હોય (જે ફરતી ગતિ આપે), અને બીજા છેડે <b>piston rod</b> લંબાયેલો હોય જે સીધી લાઇનમાં જાય. આમ ચાર link: beam (1), beam support/frame (2), connecting rod (3), crank (4).</p>
<p><b>કાર્ય:</b> crank ના ભ્રમણથી connecting rod beam ને ઓસીલેટ (ઝૂલે) કરે; beam નો બીજો છેડો piston rod ને ઊપર-નીચે ખસેડે. પરિણામે <b>ભ્રમણ ગતિ → સીધી લાઇન ગતિ</b>.</p>
<p><b>ખાસિયત:</b> પિસ્ટનને બાજુમાં (side) બળ લાગતું નથી; મોટા, ધીમા પંપ/બોઇલર feed pump માટે યોગ્ય; જૂના વરાળ એન્જિનમાં વપરાતું. આ four bar chain નું <b>beam engine inversion</b> છે (beam ને fixed ગણીને).</p>
"""),

"scotch": ("Scotch yoke mechanism (double slider crank નું inversion)", """
<p><b>રચના:</b> એક ફરતી <b>crank</b> જેના છેડે slider (block) લાગેલો; તે block એક <b>ઊભી slot</b> વાળા yoke માં સરકે છે. Yoke પોતે આડી ગાઇડમાં સીધી લાઇનમાં આગળ-પાછળ જાય છે.</p>
<p><b>કાર્ય:</b> crank ફરે ત્યારે block ઊભી slot માં ઉપર-નીચે સરકે અને yoke ને <b>આડી દિશામાં સીધી લાઇન ગતિ</b> આપે. એટલે ભ્રમણ ગતિ → સીધી લાઇન ગતિ (અને ઊલટું).</p>
<p><b>ગણિત:</b> જો crank radius r અને કોણ θ હોય, તો yoke નું displacement <b>x = r·cos θ</b> અને velocity v = −rω·sin θ — એટલે ગતિ <b>pure SHM</b> છે (connecting rod ની ઝાંખી અસર નથી).</p>
<p><b>ઉપયોગ:</b> જ્યાં ચોક્કસ SHM જોઈએ — oscillating pump, compressor (કેટલાક), valve actuation, અને ઘણી મશીન માં scotch yoke actuation.</p>
"""),

"clutch_types": ("Friction clutch ના પ્રકારો + Cone clutch", """
<p><b>પ્રકારો:</b> (1) Single plate clutch (2) Multi-plate clutch (3) Cone clutch (4) Centrifugal clutch (5) Diaphragm spring clutch (6) Semi-centrifugal clutch (7) Electromagnetic clutch.</p>
<p><b>Cone clutch:</b> એક શંકુ આકારની (cone) સપાટી બીજી ખોખરી (funnel) સપાટીમાં દબાય છે; spring ના બળથી સંપર્ક રહે. સંપર્ક ક્ષેત્રફળ વધુ હોવાથી સમાન axial બળ માટે <b>મોટું torque</b> મળે. સૂત્ર: T = μ·W·r<sub>m</sub>/sin α, જ્યાં α = cone નો અર્ધકોણ (semi-cone angle). જો α ≤ ઘર્ષણકોણ (tan α ≤ μ) હોય તો cone <b>self-locking</b> થઈ જાય અને છૂટું ન થાય — એટલે α ≈ 12.5° રાખવામાં આવે. ગેરલાભ: થોડું અસંતુલન હોય તો cone jam થાય, ઝડપી ફેરબદલ શક્ય નહીં. હવે મુખ્યત્વે single/multi-plate વપરાય.</p>
"""),

"machine_structure": ("Machine vs Structure — તફાવત", """
<table class="t"><tr><th>Machine</th><th>Structure</th></tr>
<tr><td>કોઈ એક link ને બીજા સાપેક્ષ <b>ગતિ</b> હોય</td><td>કોઈ પણ link ની સાપેક્ષ ગતિ <b>ન</b> હોય (rigid assembly)</td></tr>
<tr><td>DOF ≥ 1</td><td>DOF = 0</td></tr>
<tr><td>Force લઈને ઉપયોગી <b>work</b> કરે / energy રૂપાંતર કરે</td><td>ફક્ત <b>load ઊંચકે</b>, કોઈ work output નહીં</td></tr>
<tr><td>ઉદાહરણ: IC engine, crane, lathe, sewing machine</td><td>ઉદાહરણ: પુલ, ટ્રસ, મકાનની ફ્રેમ, ટેબલ, ટાવર</td></tr>
<tr><td>ભાગો ઘસાય/બદલવા પડે; મોટીંગ જરૂરી</td><td>ભાગો સ્થિર; મોટીંગની જરૂર નહીં</td></tr>
<tr><td>Design માં ગતિ-શાસ્ત્ર (kinematics) મુખ્ય</td><td>Design માં બળ/સ્ટ્રેન્થ (strength of materials) મુખ્ય</td></tr></table>
<p>ટૂંકમાં: બંનેમાં link/ભાગ જોડાયેલા હોય છે, પણ <b>સાપેક્ષ ગતિ</b> હોય તો machine અને ન હોય તો structure.</p>
"""),

"radial_cam": ("Radial (disc) cam — sketch સાથે", """
<p><b>રચના:</b> Radial cam એ ગોળ કે અંડાકાર-આકારની disc છે, જે શાફ્ટ પર ફરે છે. Cam નું profile કેન્દ્રથી <b>જુદા જુદા અંતરે</b> હોય — એટલે ફરતાં follower ને ઊપર-નીચે ધકેલે. Follower ની ગતિની લાઇન cam ના કેન્દ્રમાંથી પસાર થાય (radial follower).</p>
<p><b>ખાસિયત:</b> સૌથી સરળ અને સૌથી વધુ વપરાતો પ્રકાર; IC engine ના valve cam, ઓટોમેટિક મશીન માં. Base circle = સૌથી નાનું વર્તુળ; cam profile એ base circle ઉપર lift ઉમેરીને દોરાય.</p>
<p><b>Cam profile દોરવાનું ટૂંકું ક્રમ:</b> (1) base circle અને cam centre દોરો (2) follower ની ગતિની લાઇન દોરો (3) કુલ કોણને જરૂરી ભાગમાં વહેંચો (rise/dwell/return/dwell) (4) દરેક ભાગને sub-angle માં વહેંચી, આપેલ ગતિ-નિયમ (SHM/UV/UAR) પ્રમાણે lift ગણો (5) lift ને radius માં ઉમેરીને બિંદુઓ દોરો (6) બધા બિંદુઓ જોડીને smooth profile બનાવો.</p>
"""),

"up_uw": ("Uniform Pressure અને Uniform Wear theories — તફાવત અને સૂત્રો", """
<p>Clutch/brake/collar bearing માં સપાટી પર દબાણ કેવું વહેંચાય છે તેના બે ધારણા:</p>
<table class="t"><tr><th>Uniform Pressure (સરખું દબાણ)</th><th>Uniform Wear (સરખો ઘસારો)</th></tr>
<tr><td>p = constant (દરેક radius પર સરખું)</td><td>p·r = constant (એટલે p ∝ 1/r)</td></tr>
<tr><td>નવી, બરાબર ઘડેલી સપાટી માટે લાગુ</td><td>ઘસાયેલી, લાંબા વપરાશ પછીની સપાટી માટે લાગુ</td></tr>
<tr><td>T = (2/3)·μ·W·(r₂³ − r₁³)/(r₂² − r₁²)</td><td>T = (1/2)·μ·W·(r₁ + r₂)</td></tr>
<tr><td>દબાણ p = W / [π(r₂² − r₁²)]</td><td>p·r = C, અને W = 2πC(r₂ − r₁)</td></tr>
<tr><td>Torque થોડું વધુ મળે</td><td>વ્યવહારમાં સાચી (design માં આ જ વપરાય)</td></tr></table>
<p>જ્યાં W = axial load, r₁ = inner radius, r₂ = outer radius, μ = ઘર્ષણાંક. Single plate clutch માં બે સપાટી (બંને બાજુ) હોય તો T<sub>total</sub> = 2T; n પેર સપાટી માટે n·T.</p>
"""),

"chain_adv": ("Chain drive — ફાયદા અને ગેરફાયદા", """
<p><b>ફાયદા:</b> (1) <b>Slip નથી</b> — ચોક્કસ (positive) velocity ratio, belt જેવી લપસણી નહીં. (2) ટૂંકા અંતરે (shaft centre નજીક) belt કરતાં વધુ power પહોંચાડે. (3) ઓછું initial tension જોઈએ → bearing પર ઓછો ભાર. (4) ઉષ્મા, તેલ, ભેજથી ઓછું અસર પામે (belt કરતાં ટકાઉ). (5) એક chain થી ઘણા શાફ્ટ ચલાવી શકાય. (6) ઓછી જગ્યામાં મોટું speed ratio; લાંબું આયુષ્ય.</p>
<p><b>ગેરફાયદા:</b> (1) Belt કરતાં વજન વધુ અને ખર્ચ વધુ. (2) <b>Lubrication</b> જરૂરી, નહીં તો ઘસારો. (3) ઘોંઘાટ (noise) અને chain stretch થવાથી સમય જતાં adjustment જરૂરી. (4) ઊંચી ઝડપે vibration (chordal action); ઊંચી speed માટે યોગ્ય નહીં. (5) અકસ્માતે તૂટે તો જોખમ; protection cover જરૂરી. (6) લાંબા અંતર માટે belt કરતાં ઓછું યોગ્ય.</p>
<p>ઉપયોગ: સાયકલ, મોટરસાઇકલ, કન્વેયર, ઓટોમોબાઇલ ટાઇમિંગ, રોલર કન્વેયર.</p>
"""),

"rope": ("Rope ના પ્રકારો અને ઉપયોગ", """
<p><b>1) Fibre (કુદરતી/કૃત્રિમ) rope:</b> જૂત (jute), શણ (hemp), કપાસ, કે નાયલોન/પોલિએસ્ટર. લાભ: હલકું, લવચીક, સસ્તું; ગેરલાભ: ભેજ/તેલ શોષે, ઓછું આયુષ્ય, ઓછી શક્તિ.</p>
<p><b>2) Wire rope:</b> સ્ટીલના પાતળા તાર (wires) ના strands થી બનેલું — ઊંચી શક્તિ, લાંબું આયુષ્ય. પ્રકાર: (a) 6×7 (b) 6×19 (c) 6×37 (સંખ્યા = strands × દરેકમાં wires). 6×7 = કઠોર (hoisting/crane), 6×19 = સામાન્ય, 6×37 = લવચીક (મોટા pulley માટે).</p>
<p><b>ઉપયોગ:</b> (1) Crane, hoist, lift — wire rope (2) Belt drive ના સ્થાને લાંબા અંતરે power transmission (rope drive) (3) ખાણ (mining), જહાજ (ship) (4) મોટા pulley પર ઊંચી શક્તિ — rope drive, કારણ કે rope ને ગમે તે આકારે વાળી શકાય અને પોતાનું વજન ઊંચકી શકે.</p>
<p><b>Rope drive ની ખાસિયત:</b> લાંબા centre distance (10 m થી વધુ) માટે યોગ્ય, મોટી શક્તિ, પણ pulley પર ઊંડી groove જરૂરી.</p>
"""),

"dscm": ("Double slider crank chain અને તેના inversions", """
<p><b>રચના:</b> ચાર link: બે <b>slider</b> (એકબીજા સાથે કાટખૂણે સરકે) + એક <b>coupler</b> (સળિયો) + ફ્રેમ (બે લંબ ગાઇડ). Slider A આડી ગાઇડમાં, slider B ઊભી ગાઇડમાં; બંને coupler થી જોડાયેલા.</p>
<p><b>ત્રણ inversions:</b></p>
<ul>
<li><b>1) Elliptical trammel:</b> ગાઇડ (ફ્રેમ) સ્થિર; coupler પરનું બિંદુ <b>અંડાકાર</b> માર્ગ દોરે (કેન્દ્રમાં હોય તો વર્તુળ). ઉપયોગ: ellipse દોરવાનું સાધન.</li>
<li><b>2) Scotch yoke:</b> એક slider ને સ્થિર રાખીને crank ફેરવવાથી બીજો slider <b>SHM</b> (સાઈન તરંગ) ગતિ કરે. ઉપયોગ: pump, valve.</li>
<li><b>3) Oldham coupling:</b> coupler (વચ્ચેની disc) ને ફરતી રાખીને બે સમાંતર શાફ્ટને જોડવા; offset હોવા છતાં સરખી ઝડપ.</li>
</ul>
<p><b>યાદ રાખો:</b> single slider crank = 1 slider; double slider crank = 2 sliders જે લંબ દિશામાં સરકે.</p>

{{FIG:double_slider}}"""),

"pair_class": ("Kinematic pair નું વર્ગીકરણ; Lower pair અને Higher pair", """
<p><b>વર્ગીકરણ:</b></p>
<ul>
<li><b>1. સંપર્ક પ્રમાણે:</b> (a) <b>Lower pair</b> — surface contact (sliding, turning, screw, spherical) (b) <b>Higher pair</b> — point/line contact (cam-follower, gear teeth, ball bearing).</li>
<li><b>2. ગતિના પ્રકાર પ્રમાણે:</b> (a) Sliding pair (b) Turning/revolute pair (c) Rolling pair (d) Screw pair (helical) (e) Spherical/ball & socket pair.</li>
<li><b>3. સ્વતંત્રતાના અંશ પ્રમાણે:</b> (a) <b>Constrained</b> — ફક્ત એક જ ગતિ શક્ય (b) <b>Unconstrained</b> — ઘણી ગતિ શક્ય (c) <b>Successfully constrained</b> — બહારના બળ/ગુરુત્વથી એક ગતિ નિશ્ચિત થાય.</li>
<li><b>4. ઉલટાવી શકાય કે નહીં:</b> (a) Closed pair (બળ વગર પણ જોડાયેલા રહે — bearing) (b) Open pair (ફક્ત બળ/ગુરુત્વથી સંપર્કમાં — cam-follower).</li>
</ul>
<p><b>ઉદાહરણ:</b> Lower pair = શાફ્ટ અને bearing (turning pair); Higher pair = cam અને roller, બે gear ના દાંત.</p>
"""),

"thrust": ("Thrust bearing ના પ્રકારો અને ઉપયોગ", """
<p><b>થ્રસ્ટ બેરિંગ</b> એ <b>અક્ષીય (axial) ભાર</b> ઊંચકતું bearing છે (radial bearing ફક્ત આડો ભાર ઊંચકે).</p>
<ul>
<li><b>1) Foot-step (pivot) bearing:</b> ઊભી શાફ્ટનો છેડો નીચેના સ્થિર પદ (foot) પર ટેકવાય — દા.ત. પંપ, ટર્બાઇનની ઊભી શાફ્ટ.</li>
<li><b>2) Collar bearing:</b> શાફ્ટ પર એક કે ઘણા collar (ગોળ કાંઠા) જે સ્થિર સપાટી પર ફરે — ભાર વધુ હોય તો collars ની સંખ્યા વધારાય (multi-collar).</li>
<li><b>3) Conical pivot bearing:</b> શંકુ આકારનો છેડો શંકુ ખાડામાં ફરે — સ્વયં-કેન્દ્રિત (self-centering), ભાર નાનો-મધ્યમ.</li>
<li><b>4) Flat pivot:</b> સપાટ છેડો સપાટ પદ પર ફરે — સરળ, પણ દબાણ વધુ.</li>
<li><b>5) Michell / Kingsbury (tilting pad) bearing:</b> ઝૂલતા pad પર oil film બને — ખૂબ ઓછું ઘર્ષણ, મોટા ટર્બાઇન/જનરેટર માટે.</li>
<li><b>6) Ball/roller thrust bearing:</b> rolling element વાળું — ઓછું ઘર્ષણ, ઊંચી ઝડપ.</li>
</ul>
<p><b>સૂત્ર (uniform wear):</b> T = μ·W·r<sub>m</sub>, જ્યાં r<sub>m</sub> = (r₁+r₂)/2; collars n હોય તો T<sub>total</sub> = n·μ·W·r<sub>m</sub>. Power lost = 2πNT/60.</p>
"""),

"drive_sel": ("Power transmission માટે Drive selection ના માપદંડ", """
<p>Drive પસંદ કરતી વખતે નીચેના મુદ્દા જોવાય:</p>
<ul>
<li><b>1) જરૂરી power અને torque</b> — kW અને N·m; overload કેટલો સહેવો પડશે.</li>
<li><b>2) ઝડપ (speed) અને speed ratio</b> — કેટલું reduction જોઈએ; ચોકસાઈ કેટલી (belt = slip શક્ય, chain/gear = positive).</li>
<li><b>3) Centre distance (અંતર):</b> ટૂંકું → gear/chain; લાંબું (3 m થી વધુ) → belt/rope.</li>
<li><b>4) શાફ્ટની ગોઠવણ:</b> સમાંતર, છેદતી (intersecting) કે skew — એ પ્રમાણે gear નો પ્રકાર.</li>
<li><b>5) પર્યાવરણ:</b> ધૂળ, ભેજ, ઉષ્મા, રસાયણ — belt કરતાં chain ટકે; ખাদાની જગ્યામાં gear.</li>
<li><b>6) જગ્યા અને વજન</b> — ઓછી જગ્યામાં મોટું ratio → worm/compound gear.</li>
<li><b>7) ખર્ચ, maintenance, આયુષ્ય, અવાજ</b> — belt સસ્તું પણ બદલવું પડે; gear મોંઘું પણ લાંબું ટકે.</li>
<li><b>8) Slip સહન થાય કે નહીં</b> — ઘડિયાળ/મશીન ટૂલ માં slip ન ચાલે → gear.</li>
</ul>
<p>ટૂંકમાં: લાંબું અંતર + ઓછી ચોકસાઈ = belt; ટૂંકું અંતર + ચોક્કસ ratio = chain; મોટું ratio/ભાર = gear.</p>
"""),

"belt_vr": ("Simple belt drive નું velocity ratio (figure સાથે)", """
<p><b>રચના:</b> બે pulley — driver (વ્યાસ d₁, ઝડપ N₁) અને driven (વ્યાસ d₂, ઝડપ N₂), જેમના પર પટ્ટો ચઢેલો. Slip ન હોય તો પટ્ટાની ઝડપ બંને pulley પર સરખી:</p>
<p style="text-align:center">v = π·d₁·N₁/60 = π·d₂·N₂/60 &nbsp;⟹&nbsp; <b>N₂/N₁ = d₁/d₂</b></p>
<p>એટલે <b>velocity ratio = driver ની ઝડપ / driven ની ઝડપ = d₂/d₁</b> (મોટી pulley ધીમી ફરે).</p>
<p><b>Slip સાથે:</b> N₂/N₁ = (d₁/d₂)[1 − (S₁+S₂)/100].</p>
<p><b>Belt ની લંબાઈ (open belt):</b> L = 2C + (π/2)(d₁+d₂) + (d₂−d₁)²/(4C); <b>crossed belt:</b> L = 2C + (π/2)(d₁+d₂) + (d₁+d₂)²/(4C). જ્યાં C = centre distance.</p>
<p><b>આકૃતિમાં દર્શાવવાનું:</b> બે વર્તુળ (d₁, d₂), બંને પર સ્પર્શક રેખાઓ (belt), ફરવાની દિશા તીરથી, અને N₁, N₂, d₁, d₂ નામાંકન.</p>
"""),

"vib_class": ("Vibration નું વર્ગીકરણ (classification)", """
<ul>
<li><b>1. કારણ પ્રમાણે:</b> (a) <b>Free vibration</b> — કોઈ બહારના સતત બળ વગર, પોતાની natural frequency પર (b) <b>Forced vibration</b> — બહારના periodic બળથી (c) <b>Damped vibration</b> — ઘર્ષણ/અવરોધથી amplitude ધીમે ધીમે ઘટે.</li>
<li><b>2. ગતિની દિશા પ્રમાણે:</b> (a) <b>Longitudinal</b> — દોરી/સ્પ્રિંગની લંબાઈની દિશામાં આગળ-પાછળ (b) <b>Transverse</b> — લંબ દિશામાં ઉપર-નીચે (શાફ્ટનું bending) (c) <b>Torsional</b> — શાફ્ટની અક્ષ ફરતે ટ્વિસ્ટ થવું.</li>
<li><b>3. DOF પ્રમાણે:</b> single degree, two degree, multi-degree freedom system.</li>
<li><b>4. સ્વભાવ પ્રમાણે:</b> (a) <b>Linear</b> — displacement નાનું, સ્પ્રિંગ બળ displacement ના સમપ્રમાણમાં (b) <b>Non-linear</b> — મોટું displacement, સંબંધ સીધો નહીં.</li>
<li><b>5. સિસ્ટમ પ્રમાણે:</b> discrete (mass-spring) અને continuous (beam, string).</li>
</ul>
"""),

"hydro": ("Hydrodynamic lubrication (દ્રવ-ઘર્ષણ) નો સિદ્ધાંત", """
<p><b>સિદ્ધાંત:</b> જ્યારે શાફ્ટ journal માં ફરે છે, ત્યારે તેલ (lubricant) શાફ્ટ સાથે ખેંચાઈને <b>એક પાતળા પટલ (oil film)</b> રૂપે સપાટીઓ વચ્ચે ઘૂસે. શાફ્ટ ની ઝડપ વધતાં તેલનું દબાણ વધે અને શાફ્ટ <b>ઊંચકાઈ</b> જાય (એટલે metal-to-metal સંપર્ક રહે નહીં). આ wedge આકારના oil film નું દબાણ જ ભાર ઊંચકે — તેને hydrodynamic (thick film) lubrication કહે છે.</p>
<p><b>શરતો:</b> (1) પૂરતી ઝડપ (2) યોગ્ય viscosity નું તેલ (3) પૂરું તેલ અને oil groove (4) યોગ્ય clearance (5) ભાર ક્ષમતા કરતાં ઓછો.</p>
<p><b>લાભ:</b> ઘર્ષણાંક ખૂબ ઓછો (0.001–0.01), ઘસારો લગભગ શૂન્ય, લાંબું આયુષ્ય, ઊંચી ઝડપ માટે ઉત્તમ. <b>ગેરલાભ:</b> શરૂ થવા/બંધ થવા વખતે (ઝડપ ઓછી) film તૂટે; ભાર વધુ હોય તો પણ તૂટે.</p>
<p><b>ઉપયોગ:</b> ટર્બાઇન, જનરેટર, મોટા મોટર, engine ના main bearing (journal bearing) — Michell/Kingsbury thrust bearing પણ આ જ સિદ્ધાંત પર.</p>
<p><b>સરખામણી:</b> thin film (boundary) lubrication માં સપાટીઓ લગભગ સ્પર્શે છે અને ઘર્ષણ વધુ હોય.</p>
"""),

"diff_band": ("Differential band brake — રચના, કાર્ય અને સૂત્ર", """
<p><b>રચના:</b> ફરતો drum, જેના પર એક <b>લવચીક પટ્ટો (band)</b> લપેટાયેલો. પટ્ટાના બે છેડા એક <b>lever</b> પર જોડાયેલા — એક છેડો pivot (fulcrum) ની એક બાજુ અને બીજો છેડો બીજી બાજુ, જેથી બંને તાણ lever પર <b>વિરુદ્ધ દિશામાં</b> ટોર્ક આપે.</p>
<p><b>કાર્ય:</b> lever પર બળ P લગાડતાં band drum પર દબાય અને ઘર્ષણથી drum ધીમો પડે. બંને છેડાના તાણ T₁ (tight) અને T₂ (slack) lever પર વિરુદ્ધ બાજુ હોવાથી ટોર્કનો તફાવત કામ કરે — એટલે ઓછા બળથી મોટું braking torque મળે (<b>self-energising</b>).</p>
<p><b>સૂત્રો:</b> band માટે T₁/T₂ = e<sup>μθ</sup>; braking torque T = (T₁ − T₂)·r; lever સંતુલનથી P નો સંબંધ (a, b, c અંતર પ્રમાણે) મળે. જો T₂ ની દિશા એવી હોય કે તે P ને મદદ કરે તો <b>self-locking</b> થઈ શકે — એ ટાળવું પડે (નહીં તો બ્રેક છૂટે નહીં).</p>
<p><b>ઉપયોગ:</b> મોટરસાઇકલ/સ્કૂટર ના કેટલાક બ્રેક, hoist, crane, અને જ્યાં ઓછી જગ્યામાં ઊંચું braking torque જોઈએ.</p>
"""),

"follower_motion": ("Follower ની ગતિ (motion) ના પ્રકારો", """
<ul>
<li><b>1) Uniform velocity (સરખો વેગ):</b> displacement સીધી રેખામાં વધે. ગેરલાભ: શરૂઆત અને અંતે <b>અનંત (infinite) acceleration</b> થાય → આંચકો (jerk), ઘસારો. ફક્ત ધીમી ગતિ માટે.</li>
<li><b>2) Simple Harmonic Motion (SHM):</b> displacement સાઈન-વક્ર પ્રમાણે; પ્રવેગ શરૂઆતમાં મહત્તમ પણ મર્યાદિત. સૌથી વધુ વપરાય (smooth, સરળ દોરવાય).</li>
<li><b>3) Uniform acceleration & retardation (પરવલય/parabolic):</b> પ્રવેગ સ્થિર રહે; શરૂઆતમાં અને અંતે jerk સિવાય બાકી બધું સરળ; SHM કરતાં ઓછો max પ્રવેગ (એટલે ઊંચી ઝડપ માટે સારું).</li>
<li><b>4) Cycloidal motion:</b> સૌથી સરળ — શરૂઆત અને અંતે પ્રવેગ શૂન્ય, કોઈ jerk નહીં; પણ દોરવું અઘરું, વધુ કોણ જરૂરી.</li>
</ul>
<p><b>સરખામણી:</b> max velocity — UV સૌથી ઓછું, SHM વધુ; max acceleration — UV અનંત, SHM સૌથી વધુ, cycloidal સૌથી ઓછું. ઊંચી ઝડપના engine valve માટે cycloidal/UAR, સામાન્ય માટે SHM.</p>

{{FIG:disp_shm}}
{{FIG:disp_uv}}
{{FIG:disp_uarm}}"""),
}

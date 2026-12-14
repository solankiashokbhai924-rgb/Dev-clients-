import os, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figlib as F
import camfig2 as CF
import figextra as EX
import figmech as M
import figdrive as D
import figdev as V

FIGS = {}

# ---------- cams : 18 unique profiles ----------
cams = {
 # P1 Summer 2026 (4331901)
 "c_p1a":  ([(120,'shm'),(30,'dwell'),(90,'downretard'),(120,'dwell')], 40, 25, dict(roller=0, cw=True),  "knife-edge, base R25, 150 rpm CW"),
 "c_p1b":  ([(150,'uv'),(60,'dwell'),(120,'downuv'),(30,'dwell')],      42, 20, dict(roller=7.5, cw=False), "roller r7.5, least radius 20, ACW"),
 # P2 Winter 2024
 "c_p2a":  ([(120,'shm'),(30,'dwell'),(120,'downuarm'),(90,'dwell')],   30, 25, dict(roller=0, cw=False), "knife-edge, min dia 50, CCW"),
 "c_p2b":  ([(120,'shm'),(30,'dwell'),(120,'downuv'),(90,'dwell')],     25, 32, dict(roller=8, cw=True),  "roller r8, least radius 32"),
 # P3 Summer 2023
 "c_p3a":  ([(120,'shm'),(60,'dwell'),(90,'downshm'),(90,'dwell')],     42, 25, dict(roller=0, cw=False), "disc cam, base dia 50, ACW"),
 "c_p3b":  ([(60,'shm'),(90,'dwell'),(60,'downuv'),(150,'dwell')],      30, 25, dict(roller=0, cw=True),  "knife-edge, least radius 25, 120 rpm"),
 # P4 Winter 2025 (OLD)
 "c_p4a":  ([(90,'shm'),(30,'dwell'),(60,'downuv'),(180,'dwell')],      40, 40, dict(roller=0, cw=True),  "knife-edge, base R40"),
 "c_p4b":  ([(120,'uv'),(30,'dwell'),(90,'downuv'),(120,'dwell')],      50, 25, dict(roller=10, cw=True), "roller r10, base R25, U.V."),
 # P5 Summer 2024
 "c_p5a":  ([(120,'shm'),(30,'dwell'),(120,'downshm'),(90,'dwell')],    30, 25, dict(flat=1, cw=True),    "flat-faced follower, face dia 25"),
 "c_p5b":  ([(90,'uarm'),(30,'dwell'),(120,'downuarm'),(120,'dwell')],  25, 25, dict(roller=15, cw=True), "roller r15, base R25, U.A.R."),
 # P6 Winter 2022
 "c_p6a":  ([(150,'shm'),(60,'dwell'),(100,'downuv'),(50,'dwell')],     30, 20, dict(roller=0, cw=True),  "knife-edge, least radius 20, 120 rpm"),
 "c_p6b":  ([(120,'shm'),(30,'dwell'),(150,'downuarm'),(60,'dwell')],   30, 25, dict(roller=7.5, cw=True),"roller r7.5, base R25"),
 # P7 Summer 2025
 "c_p7c":  ([(90,'shm'),(90,'dwell'),(90,'downshm'),(90,'dwell')],      50, 40, dict(roller=0, cw=True),  "knife-edge, stroke 50, base R40, CW"),
 # P8 Winter 2023
 "c_p8a":  ([(120,'shm'),(30,'dwell'),(60,'downshm'),(150,'dwell')],    50, 25, dict(roller=0, cw=True),  "knife-edge, base dia 50, 100 rpm CW"),
 # P9 DI03000141 Winter 2025
 "c_p9a":  ([(120,'shm'),(30,'dwell'),(120,'downuarm'),(90,'dwell')],   50, 25, dict(roller=0, cw=False), "knife-edge, min dia 50, CCW"),
 "c_p9b":  ([(120,'shm'),(30,'dwell'),(90,'downuv'),(120,'dwell')],     25, 32, dict(roller=8, cw=True),  "roller r8, least radius 32"),
 # P10 DI03000141 Summer 2026
 "c_p10a": ([(90,'shm'),(30,'dwell'),(60,'downshm'),(180,'dwell')],     40, 40, dict(roller=0, cw=True, offset=20), "knife-edge, offset e = 20, base R40"),
 "c_p10b": ([(120,'shm'),(60,'dwell'),(120,'downuv'),(60,'dwell')],     40, 25, dict(roller=10, cw=False),"roller r10, base R25, ACW"),
}

for k, (segs, h, rb, kw, note) in cams.items():
    # v2 construction: verified profile geometry (knife-edge / roller / flat face, with offset)
    FIGS[k] = CF.cam_figure(segs, h, rb, roller=kw.get("roller", 0), flat=kw.get("flat", 0),
                            offset=kw.get("offset", 0), cw=kw.get("cw", True), note=note)

# displacement diagrams (theory)
FIGS["flywheel_rim"] = EX.flywheel_rim()
FIGS["cam_types"] = EX.cam_types()
FIGS["chain_drive"] = EX.chain_drive()
FIGS["friction_block"] = EX.friction_block()
FIGS["structure_vs_machine"] = EX.structure_vs_machine()
FIGS["dyn_class_tree"] = EX.dyn_class_tree()
FIGS["fly_vs_gov"] = EX.fly_vs_gov()

FIGS["disp_shm"]  = F.disp_diagram([(180, 'shm'), (180, 'dwell')], 40, "S.H.M. — sinusoidal displacement")
FIGS["disp_uv"]   = F.disp_diagram([(180, 'uv'), (180, 'dwell')], 40, "Uniform velocity")
FIGS["disp_uarm"] = F.disp_diagram([(180, 'uarm'), (180, 'dwell')], 40, "Uniform acceleration & retardation")

# mechanisms
FIGS.update({
 "scotch_yoke": M.scotch_yoke(),
 "trammel": M.trammel(),
 "oldham": M.oldham(),
 "beam_engine": M.beam_engine(),
 "slider_crank": M.slider_crank(),
 "vel_slider_crank": M.vel_slider_crank(),
 "klein": M.klein(),
 "fourbar_vel": M.fourbar_vel(),
 "quick_return": M.quick_return(),
 "qr_fourbar": M.qr_fourbar(),
 "constrained_types": M.constrained_types(),
 "double_slider": M.double_slider_explain(),
})
# gears / belts / balancing / vibration
FIGS.update({
 "gear_simple": D.gear_simple(),
 "gear_compound6": D.gear_compound6(),
 "gtrain_s23": D.gear_compound6((80, 40, 50, 25, 50, 20)),
 "gtrain_s26b": D.gear_compound6((25, 60, 30, 100, 32, 84)),
 "reverted_vs_compound": D.reverted_vs_compound(),
 "epicyclic": D.epicyclic(),
 "belt_open": D.belt_open(),
 "belt_crossed": D.belt_crossed(),
 "stepped_pulley": D.stepped_pulley(),
 "fast_loose": D.fast_loose(),
 "balance_polygon": D.balance_polygon(),
 "two_plane": D.two_plane(),
 "vib_long_trans": D.vib_long_trans(),
 "vib_types": D.vib_types(),
})
# bearings / clutches / brakes / dynamometers / governors / TMD
FIGS.update({
 "pivot_flat": V.pivot_flat(),
 "pivot_conical": V.pivot_conical(),
 "collar_bearing": V.collar_bearing(),
 "clutch_single": V.clutch_single(),
 "clutch_multi": V.clutch_multi(),
 "clutch_cone": V.clutch_cone(),
 "clutch_centrifugal": V.clutch_centrifugal(),
 "brake_block": V.brake_block(),
 "brake_band": V.brake_band(),
 "brake_diff_band": V.brake_diff_band(),
 "brake_band_block": V.brake_band_block(),
 "brake_internal": V.brake_internal(),
 "rope_brake": V.rope_brake(),
 "prony_brake": V.prony_brake(),
 "watt_governor": V.watt_governor(),
 "porter_governor": V.porter_governor(),
 "proell_governor": V.proell_governor(),
 "hartnell_governor": V.hartnell_governor(),
 "tmd_4stroke": V.tmd_4stroke(),
 "tmd_steam": V.tmd_steam(),
})

if __name__ == "__main__":
    for k, v in FIGS.items():
        open(os.path.join(F.OUT, k + ".svg"), "w", encoding="utf-8").write(v)
    json.dump({k: len(v) for k, v in FIGS.items()}, open(os.path.join(F.OUT, "index.json"), "w"), indent=1)
    tot = sum(len(v) for v in FIGS.values())
    print("figures:", len(FIGS), "total bytes:", tot)

# ---------- convert $_{..}$ / $^{..}$ pseudo-math into SVG tspans ----------
import re as _re
SUB = {"0":"₀","1":"₁","2":"₂","3":"₃","4":"₄","5":"₅","6":"₆","7":"₇","8":"₈","9":"₉",
       "a":"ₐ","e":"ₑ","h":"ₕ","i":"ᵢ","j":"ⱼ","k":"ₖ","l":"ₗ","m":"ₘ","n":"ₙ","o":"ₒ",
       "p":"ₚ","r":"ᵣ","s":"ₛ","t":"ₜ","u":"ᵤ","v":"ᵥ","x":"ₓ"}
def _sub(m):
    inner = m.group(1)
    if all(ch in SUB for ch in inner):
        return "".join(SUB[ch] for ch in inner)
    return f'<tspan baseline-shift="-25%" font-size="72%">{inner}</tspan>'
def _sup(m):
    return f'<tspan baseline-shift="35%" font-size="72%">{m.group(1)}</tspan>'
def fix_text(s):
    s = _re.sub(r'\$\^\{([^{}]*)\}\$', _sup, s)
    s = _re.sub(r'\$_\{([^{}]*)\}\$', _sub, s)
    s = _re.sub(r'\$\^(\w)\$', lambda m: _sup(type("M", (), {"group": lambda self, i: m.group(1)})()), s)
    s = _re.sub(r'\$_(\w)\$', lambda m: _sub(type("M", (), {"group": lambda self, i: m.group(1)})()), s)
    return s

for k in list(FIGS):
    FIGS[k] = fix_text(FIGS[k])

import json,re
rows=json.load(open("qbank.json"))
R3=[
("def_terms",r"define.*(solid link|link|pair|mechanism|machine|structure|element|kinematic|dynamic)"),
("machine_structure",r"machine\s*(&amp;|&|and)\s*structure"),
("pair_class",r"classify kinematic pair|kinematic pairs classified|lower pair\s*(&amp;|&|and)\s*higher pair|higher pair and lower pair"),
("inv_sscm",r"inversions of single slider crank"),
("beam_engine",r"beam engine"),
("trammel",r"elliptical trammel"),
("scotch",r"scotch yoke"),
("oldham",r"oldham"),
("dscm",r"double slider crank"),
("cam_types_followers",r"types of cams|classif\w* of follower|classify the followers|types of followers?|classify.*follower"),
("cam_function",r"function of cam|components of cam"),
("cam_terms",r"base circle|pitch point|pressure angle|prime circle"),
("cam_dwell",r"\bdwell\b|\blift\b"),
("radial_cam",r"radial cam"),
("follower_motion",r"follower motion|type of follower motion"),
("pt_class",r"classif\w* of mechanical power transmission|classify mechanical power transmission"),
("slip",r"\bslip\b"),
("chain_adv",r"chain drive"),
("rope",r"types of rope"),
("gear_terms",r"pitch circle|module|circular pitch|pitch diameter"),
("gear_class",r"classification of gear"),
("gear_train_cmp",r"reverted gear train|simple gear train and compound|types of gear train"),
("flywheel",r"function of flywheel|types of flywheel|flywheel\s*(&amp;|&|and)\s*governor|flywheel.*governor|governor.*flywheel"),
("tmd",r"turning moment diagram"),
("governor",r"watt governor|proell|hartnell"),
("friction",r"define friction"),
("brake_types",r"define brake|types of brake"),
("brake_vs_dyn",r"brake\s*(&amp;|&|and)\s*dynamometer"),
("clutch_types",r"friction clutches|cone clutch"),
("up_uw",r"uniform pressure"),
("thrust",r"thrust bearing"),
("hydro",r"hydrodynamic"),
("vib_def",r"frequency|resonance|free vibration|period|cycle|degree of freedom|amplitude"),
("vib_cause",r"causes of vibration|how are they caused"),
("vib_class",r"classification of vibration|types of vibrating systems|types of vibration"),
("balancing_need",r"static balancing|need of balancing|unbalance"),
("drive_sel",r"drive selection"),
("diff_band",r"differential band brake"),
("belt_vr",r"velocity ratio of simple belt"),
]
R4=[
("kinematic_chain_check",r"check it with mathematical formula"),
("vel_diagram_sscm",r"velocity diagram of single slider|procedure to draw velocity"),
("quick_return",r"quick return"),
("clutch_single",r"single plate clutch|single-plate clutch"),
("brake_class",r"classify brakes"),
("flywheel_num",r"cast iron flywheel|flywheel.*rpm"),
("tmd_4s",r"turning moment diagram"),
("bal_same_plane",r"same plane|balancing of different masses|balancing mass by graphical"),
("bal_two_plane",r"different planes"),
("mech_inv",r"mechanism and inversion"),
("constrained",r"constrained motion"),
("thrust",r"thrust bearing"),
("hydro",r"hydrodynamic"),
("gear_adv",r"advantages of gear drive"),
("epicyclic",r"epicyclic"),
("governor_cf",r"centrifugal governor"),
("watt_gov",r"watt governor"),
("vib_types",r"types of vibrating systems|vibration\s*(&amp;|&|and)\s*forced|types of vibration|longitudinal vibration|causes of vibration"),
("vib_def",r"degree of freedom|amplitude|cycle"),
("inv_fourbar",r"inversions? of four bar|inversion of four bar"),
("vel_fourbar",r"four bar chain.*velocity|relative velocity method to find velocity"),
("cone_clutch",r"cone clutch"),
("rope_brake",r"rope brake"),
("prony",r"prony"),
("diff_band",r"differential band brake"),
("band_block",r"band and block brake"),
("tmd_steam",r"double acting steam engine"),
("fly_vs_gov",r"flywheel and governor|compare flywheel"),
("strut_machine",r"structure and machine|structure and mechanism"),
("brake_vs_dyn",r"brake and dynamometer"),
("dyn_class",r"classification of dynamometer"),
("clutch_sketch",r"neat sketch of single plate clutch|single-plate clutch with notation"),
("gear_num",r"compound gear train"),
("belt_num",r"belt over|pulley.*rpm.*find power"),
("chain_adv",r"chain drive"),
("rope_adv",r"rope drive"),
("static_dynamic_bal",r"static balancing and dynamic balancing"),
("cam_types",r"types of cam"),
("cam_terms",r"base circle"),
("flywheel_types",r"types of flywheel"),
("governor_types",r"types of governors"),
("scotch",r"scotch yoke"),
("pair_class",r"lower pair\s*(&amp;|&|and)\s*higher pair|kinematic pairs classified"),
("centrifugal_clutch",r"centrifugal clutch"),
]
R7=[
("cam_profile",r"cam profile|draw the profile|disc cam|knife-edge|roller follower|flat face follower|follower.*lift"),
("bearing_num",r"foot step bearing|multi-collar|conical pivot|conical bearing|collar"),
("bearing_derive",r"derive.*(collar|pivot|torque|friction torque)"),
("belt_derive",r"prove 2\.3|prove t1/t2|derive t1/t2|derive the condition for maximum power|prove tn/t0|derive.*belt"),
("clutch_num",r"multi-?plate clutch"),
("belt_num",r"belt|pulley.*transmits|arc of contact"),
("flywheel_num",r"engine \d+ rpm|flywheel.*mass|coefficient of fluctuation"),
("balancing",r"balanc"),
("klein",r"klein"),
("fourbar_vel",r"four bar chain"),
("sscm_vel",r"single slider crank mechanism and its velocity"),
("gear_num",r"compound gear train|gear train of a machine tool|two parallel shafts"),
("fly_vs_gov",r"function of flywheel|flywheel and governor"),
("governor",r"hartnell|watt governor|governor"),
("kin_pair_class",r"classify kinematic pair"),
("beam_oldham",r"beam engine.*oldham|oldham"),
("constrained",r"constrained motion"),
("rope_brake",r"rope brake"),
("pulley_drive",r"stepped pulley|slip\s*(&amp;|&|and)\s*creep"),
("gear_train_types",r"epicyclic gear train\s*(&amp;|&|and)\s*reverted|reverted gear train"),
]
def run(rows, rules):
    out=[]
    for r in rows:
        t="OTHER"
        for k,pat in rules:
            if re.search(pat,r["text"],re.I): t=k; break
        out.append(dict(r,topic=t))
    return out
allr=[]
for mk,rules in ((3,R3),(4,R4),(7,R7)):
    allr+=run([x for x in rows if x["marks"]==mk],rules)
json.dump(allr,open("topics.json","w"),ensure_ascii=False,indent=1)
from collections import Counter
for mk in (3,4,7):
    sub=[x for x in allr if x["marks"]==mk]; c=Counter(x["topic"] for x in sub)
    print(f"\n== {mk} MARKS ({len(sub)}) : {len(c)} topics")
    for t,n in c.most_common():
        ps=sorted({x["paper"] for x in sub if x["topic"]==t})
        print(f"{n:2d} {t:20s} p{ps}")

import json,re
rows=json.load(open("qbank.json"))
# (marks, priority, topic_key, regex)  -- first match in order wins
R=[
(3,"def_terms",r"define.*(link|pair|mechanism|machine|structure|element|kinematic|dynamic)|define:\s*\(?1?\)?\s*(solid link|link|lower pair|higher pair|sliding pair)"),
(3,"machine_structure",r"machine\s*(&|and)\s*structure"),
(3,"pair_lower_higher",r"lower pair\s*(&|and)\s*higher pair|higher pair and lower pair"),
(3,"inv_sscm",r"inversions of single slider crank"),
(3,"beam_engine",r"beam engine"),
(3,"trammel",r"elliptical trammel"),
(3,"scotch",r"scotch yoke"),
(3,"oldham",r"oldham"),
(3,"dscm",r"double slider crank"),
(3,"cam_types_followers",r"types of cams|classification of follower|classify the followers|types of followers|types of follower|classify.*follower"),
(3,"cam_function",r"function of cam|components of cam"),
(3,"cam_terms",r"base circle|pitch point|pressure angle"),
(3,"cam_dwell",r"prime circle|\blift\b.*\bdwell\b|dwell"),
(3,"radial_cam",r"radial cam"),
(3,"follower_motion",r"follower motion|type of follower motion"),
(3,"pt_class",r"classification of mechanical power transmission"),
(3,"slip",r"\bslip\b"),
(3,"chain_adv",r"chain drive"),
(3,"rope",r"types of rope"),
(3,"gear_terms",r"pitch circle|module|circular pitch|pitch diameter|\bpitch\b"),
(3,"gear_class",r"classification of gear"),
(3,"gear_train_cmp",r"reverted gear train|simple gear train and compound|types of gear train"),
(3,"flywheel",r"function of flywheel|types of flywheel|flywheel\s*(&|and)\s*governor|flywheel.*governor|governor.*flywheel"),
(3,"tmd",r"turning moment diagram"),
(3,"governor",r"watt governor|proell|hartnell|centrifugal governor"),
(3,"friction",r"define friction"),
(3,"brake_types",r"define brake|types of brake"),
(3,"brake_vs_dyn",r"brake\s*(&|and)\s*dynamometer"),
(3,"clutch_types",r"friction clutches|cone clutch"),
(3,"up_uw",r"uniform pressure"),
(3,"thrust",r"thrust bearing"),
(3,"hydro",r"hydrodynamic"),
(3,"vib_def",r"frequency|resonance|free vibration|period|cycle|degree of freedom"),
(3,"vib_cause",r"causes of vibration|vibration\? how are they caused"),
(3,"vib_class",r"classification of vibration|types of vibrating systems"),
(3,"balancing_need",r"static balancing|need of balancing|unbalance"),
(3,"drive_sel",r"drive selection"),
(3,"diff_band",r"differential band brake"),
(3,"belt_vr",r"velocity ratio of simple belt"),
]
R4=[
(4,"kinematic_chain_check",r"check it with mathematical formula|kinematic chain and check"),
(4,"vel_diagram_sscm",r"procedure to draw velocity diagram|velocity diagram of single slider"),
(4,"quick_return",r"quick return"),
(4,"clutch_single",r"single plate clutch"),
(4,"brake_class",r"classify brakes"),
(4,"flywheel_num",r"cast iron flywheel|flywheel.*rpm|flywheel.*find"),
(4,"tmd_4s",r"turning moment diagram for a four|turning moment diagram for four|tmd.*four stroke"),
(4,"bal_same_plane",r"revolving in the same plane|same plane;|balancing of different masses"),
(4,"bal_two_plane",r"different planes"),
(4,"mech_inv",r"mechanism and inversion"),
(4,"constrained",r"constrained motion"),
(4,"thrust",r"thrust bearing"),
(4,"hydro",r"hydrodynamic"),
(4,"gear_adv",r"advantages of gear drive"),
(4,"epicyclic",r"epicyclic"),
(4,"governor_cf",r"centrifugal governor"),
(4,"vib_types",r"types of vibrating systems|longitudinal vibration|free vibration\s*(&|and)\s*forced"),
(4,"inv_fourbar",r"inversions of four bar"),
(4,"vel_fourbar",r"relative velocity method to find velocity and acceleration of four bar|four bar chain.*velocity"),
(4,"cone_clutch",r"cone clutch"),
(4,"rope_brake",r"rope brake"),
(4,"diff_band",r"differential band brake"),
(4,"tmd_steam",r"double acting steam engine"),
(4,"fly_vs_gov",r"flywheel and governor|compare flywheel"),
(4,"lower_higher",r"lower pair\s*(&|and)\s*higher pair|higher pair"),
(4,"strut_machine",r"structure and machine"),
(4,"brake_vs_dyn",r"brake and dynamometer"),
(4,"dyn_class",r"classification of dynamometer"),
(4,"clutch_sketch",r"neat sketch of single plate clutch"),
(4,"gear_num",r"compound gear train"),
(4,"belt_num",r"belt over|pulley.*rpm.*find power|belt.*power transmitted"),
]
R7=[
(7,"cam_profile",r"cam profile|draw the profile|cam.*lift"),
(7,"bearing_num",r"foot step bearing|multi-collar|conical pivot|conical bearing|collar"),
(7,"bearing_derive",r"derive.*(collar|pivot|torque)"),
(7,"belt_derive",r"prove.*2\.3|prove t1/t2|derive t1/t2|derive the condition for maximum power|prove tn/t0"),
(7,"belt_num",r"belt drive|belt \d|pulley.*transmits|arc of contact|belt.*width"),
(7,"flywheel_num",r"engine \d+ rpm|flywheel.*mass|coefficient of fluctuation"),
(7,"balancing",r"balanc"),
(7,"klein",r"klein"),
(7,"fourbar_vel",r"four bar chain mechanism and its velocity|four bar chain mechanism to find velocity"),
(7,"sscm_vel",r"single slider crank mechanism and its velocity"),
(7,"cam_sketch",r"cam profile|disc cam|roller follower|knife-edge"),
(7,"clutch_num",r"multi-plate clutch"),
(7,"gear_num",r"compound gear train|gear train of a machine tool|two parallel shafts.*module"),
(7,"governor",r"hartnell|watt governor|governor"),
(7,"fly_vs_gov",r"function of flywheel|flywheel and governor"),
(7,"kin_pair_class",r"classify kinematic pair"),
]
def key(marks):
    return {3:R,4:R4,7:R7}[marks]
out=[]
for r in rows:
    t=None
    for mk,k,pat in key(r["marks"]):
        if re.search(pat,r["text"],re.I):
            t=k; break
    out.append(dict(r,topic=t or "UNMATCHED"))
json.dump(out,open("qclust.json","w"),ensure_ascii=False,indent=1)
from collections import Counter,defaultdict
for mk in (3,4,7):
    sub=[o for o in out if o["marks"]==mk]
    c=Counter(o["topic"] for o in sub)
    print(f"\n===== {mk} MARKS: {len(sub)} questions, {len(c)} topics =====")
    for t,n in c.most_common():
        papers=sorted({o["paper"] for o in sub if o["topic"]==t})
        print(f"{n:2d}  {t:22s} papers={papers}")

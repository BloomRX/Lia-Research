"""Replay de âncoras semânticas e inspeção de cápsulas. Python 3.11+, stdlib."""
from __future__ import annotations

import argparse
import json
import math
import platform
from dataclasses import dataclass
from pathlib import Path
from random import Random

Vec = tuple[float, ...]
Key = tuple[str, str, str]
FRANJA_E = ("couro", "E", "franja")
FRANJA_D = ("couro", "D", "franja")
COSTURA_E = ("roupa", "E", "costura")
COSTURA_D = ("roupa", "D", "costura")
CHARTS = (FRANJA_E, FRANJA_D, COSTURA_E, COSTURA_D)
EPS = 1e-11


def add(a: Vec, b: Vec) -> Vec:
    return tuple(x + y for x, y in zip(a, b))


def sub(a: Vec, b: Vec) -> Vec:
    return tuple(x - y for x, y in zip(a, b))


def mul(a: Vec, k: float) -> Vec:
    return tuple(x * k for x in a)


def dot(a: Vec, b: Vec) -> float:
    return sum(x * y for x, y in zip(a, b))


def lerp(a: Vec, b: Vec, t: float) -> Vec:
    return add(a, mul(sub(b, a), t))


def distance(a: Vec, b: Vec) -> float:
    return math.dist(a, b)


def clamp(value: float) -> float:
    return min(1.0, max(0.0, value))


def norm(p: Vec) -> Vec:
    length = math.sqrt(dot(p, p))
    return mul(p, 1 / length) if length > EPS else p


def cross(a: Vec, b: Vec) -> Vec:
    x, y, z = a
    u, v, w = b
    return (y*w - z*v, z*u - x*w, x*v - y*u)


def blend(values: tuple[Vec, ...], weights: Vec) -> Vec:
    return tuple(sum(w * x for w, x in zip(weights, axis)) for axis in zip(*values))


def barycentric(p: Vec, a: Vec, b: Vec, c: Vec) -> Vec | None:
    ab, ac, ap = sub(b, a), sub(c, a), sub(p, a)
    bb, bc, cc = dot(ab, ab), dot(ab, ac), dot(ac, ac)
    det = bb * cc - bc * bc
    if det <= EPS * bb * cc or min(bb, cc) <= EPS:
        return None
    v = (cc * dot(ab, ap) - bc * dot(ac, ap)) / det
    w = (bb * dot(ac, ap) - bc * dot(ab, ap)) / det
    return (1.0 - v - w, v, w)


def inside(weights: Vec | None) -> bool:
    return weights is not None and min(weights) >= -EPS


def project_parameter(p: Vec, a: Vec, b: Vec) -> float:
    d = sub(b, a)
    d2 = dot(d, d)
    return clamp(dot(sub(p, a), d) / d2) if d2 > EPS else 0.0


def position(key: Key, uv: Vec, new: bool) -> Vec:
    """Função analítica contínua usada para comparar a amostra discreta."""
    u, v = uv
    chart, side, _ = key
    sign = -1 if side == "E" else 1
    if chart == "couro":
        x = sign * (0.091 - 0.081*u)
        y = 0.141 + 0.065*v
        z = 0.042 + 0.013*u*v
    else:
        # Dois lados têm chart de autoria separado, ainda que se aproximem no espaço.
        x = sign * (0.063 - 0.053*u)
        y = -0.084 + 0.076*v
        z = 0.022 + 0.011*u*v
    if new:
        x += (-0.034 if side == "E" else -0.005) * (0.78 + 0.22*v)
        y += 0.003*v + 0.002*u*v
        z += 0.003*u - 0.002*v
    return (x, y, z)


def atlas_uv(key: Key, uv: Vec, new: bool) -> Vec:
    """O UV de render pode ser reempacotado sem mudar o chart da âncora."""
    u, v = uv
    slot = CHARTS.index(key)
    if new:
        return (0.01 + .25*(3-slot) + .22*v, 0.05 + .85*(1-u))
    return (0.01 + .25*slot + .22*u, 0.05 + .85*v)


def skin_weight(key: Key, uv: Vec) -> float:
    u, v = uv
    return 0.08 + .62*u + .13*v + (.03 if key[1] == "E" else 0.0)


def pose(key: Key, uv: Vec, p: Vec, t: float) -> Vec:
    """Morph autoral seguido de LBS com uma junta móvel e uma estática."""
    u, v = uv
    w = skin_weight(key, uv)
    shape = add(p, mul((.004*u*v, .004*(1-u)*v, .012*u*(1-v)), t))
    x, y, z = sub(shape, (0.0, .065, 0.0))
    angle = t * (.85 if key[1] == "E" else -.61)
    rot = add((x*math.cos(angle)-y*math.sin(angle), x*math.sin(angle)+y*math.cos(angle), z), (0.0, .065, 0.0))
    return lerp(shape, rot, w)


@dataclass(frozen=True)
class Face:
    face_id: str
    key: Key
    chart_points: tuple[Vec, Vec, Vec]
    points: tuple[Vec, Vec, Vec]

    @property
    def frame_ok(self) -> bool:
        a, b, c = self.points
        area_normal = cross(sub(b, a), sub(c, a))
        return dot(area_normal, area_normal) > EPS**2

    def at(self, weights: Vec, time: float = 0.0) -> Vec:
        points = self.points
        if time != 0:
            points = tuple(pose(self.key, uv, p, time) for uv, p in zip(self.chart_points, self.points))
        return blend(points, weights)


@dataclass(frozen=True)
class Anchor:
    identifier: str
    key: Key
    chart_revision: str
    uv: Vec
    face_index: int
    old_bary: Vec
    old_world: Vec
    cloth_or_hair: str


def mesh(new: bool, *, variant: str = "base", permute: bool = True) -> list[Face]:
    widths = (5, 7, 6, 8) if new else (2, 2, 2, 2)
    output = []
    for slot, (key, nx) in enumerate(zip(CHARTS, widths)):
        if variant == "chart_removed" and key == FRANJA_E:
            continue
        limit = .58 if variant == "domain_cut" and key == FRANJA_E else 1.0
        ny = nx - 1
        for i in range(nx):
            for j in range(ny):
                u0, u1 = i * limit / nx, (i+1) * limit / nx
                v0, v1 = j / ny, (j+1) / ny
                a,b,c,d = (u0,v0),(u1,v0),(u1,v1),(u0,v1)
                cells = ((a,b,d),(b,c,d)) if new and (i+j) % 2 else ((a,b,c),(a,c,d))
                for triangle, uv in enumerate(cells):
                    xyz = tuple(position(key, p, new) for p in uv)
                    if variant == "flat" and key == FRANJA_E:
                        xyz = (xyz[0], xyz[0], xyz[0])
                    output.append(Face(f"{slot}:{i}:{j}:{triangle}", key, uv, xyz))
    if new and permute:
        Random(528).shuffle(output)
    return output


def chart_candidates(faces: list[Face], key: Key, uv: Vec) -> list[tuple[int, Face, Vec]]:
    out = []
    for i, face in enumerate(faces):
        if face.key == key:
            weights = barycentric(uv, *face.chart_points)
            if inside(weights):
                out.append((i, face, weights))
    return out


def build_anchors(base: list[Face]) -> list[Anchor]:
    uv_samples = ((.18,.21), (.43,.37), (.64,.79), (.83,.30), (.95,.74), (1.0,.51))
    anchors = []
    for sheet, side, region in CHARTS:
        key = (sheet, side, region)
        for i, uv in enumerate(uv_samples, 1):
            face_index, face, weights = min(chart_candidates(base, key, uv), key=lambda x:x[1].face_id)
            anchors.append(Anchor(f"{sheet}.{side}.{region}.{i:02}", key, "1", uv, face_index, weights, face.at(weights),
                                  "hair" if sheet=="couro" else "cloth"))
    return anchors


def nearest(faces: list[Face], p: Vec) -> tuple[Face, Vec]:
    best = None
    for face in faces:
        pts = face.points
        candidates = []
        projected = barycentric(p, *pts)
        if inside(projected):
            candidates.append(projected)
        for i,j in ((0,1),(1,2),(2,0)):
            k = project_parameter(p, pts[i], pts[j])
            weights = [0.0,0.0,0.0]
            weights[i],weights[j] = 1-k,k
            candidates.append(tuple(weights))
        for weights in candidates:
            error = distance(p, face.at(weights))
            if best is None or (error,face.face_id) < best[:2]:
                best = (error,face.face_id,face,weights)
    return best[2],best[3]


def remap(faces: list[Face], anchor: Anchor, chart_revision: str) -> tuple[Face | None, Vec | None, str]:
    if anchor.chart_revision != chart_revision:
        return None,None,"revisao-de-chart-incompativel"
    if not any(face.key == anchor.key for face in faces):
        return None,None,"chart-ausente"
    candidates = chart_candidates(faces, anchor.key, anchor.uv)
    if not candidates:
        return None,None,"fora-do-dominio"
    valid = [entry for entry in candidates if entry[1].frame_ok]
    if not valid:
        return None,None,"face-colapsada"
    hits = [item for item in valid if min(item[2]) > EPS]
    if len(hits) > 1:
        return None,None,"chart-sobreposto"
    _, face, weights = min(valid, key=lambda x:x[1].face_id)
    root = face.at(weights)
    # Uma borda compartilhada é legítima quando os dois mapas coincidem em 3D.
    if any(distance(root, candidate.at(candidate_weights)) > 1e-6 for _, candidate, candidate_weights in valid):
        return None,None,"borda-de-chart-descontinua"
    return face,weights,"ok"


def millimetres(x: float) -> float:
    return round(x*1000, 7)


def angle_degrees(a: Vec, b: Vec) -> float:
    return round(math.degrees(math.acos(max(-1.0,min(1.0,dot(norm(a),norm(b)))))),7)


def frame_test(face: Face, weights: Vec, anchor: Anchor) -> dict:
    """Compara a primeira aresta ao Jacobiano geométrico do chart na mesma face."""
    a,b,c = face.points
    uv_a,uv_b,uv_c = face.chart_points
    du1,dv1 = sub(uv_b,uv_a)
    du2,dv2 = sub(uv_c,uv_a)
    edge, other = sub(b,a),sub(c,a)
    determinant = du1*dv2-du2*dv1
    derivative = mul(sub(mul(edge,dv2),mul(other,dv1)),1/determinant)
    u,v = anchor.uv
    reference = sub(position(anchor.key,(u+.0001,v),True),position(anchor.key,(u-.0001,v),True))
    root = face.at(weights)
    # Uma ponta de referência a 12 mm da raiz, isolando orientação de posição.
    a_tip = add(root,mul(norm(edge),.012))
    b_tip = add(root,mul(norm(derivative),.012))
    ref_tip = add(root,mul(norm(reference),.012))
    return {
        "aresta_erro_graus":angle_degrees(edge,reference),
        "chart_erro_graus":angle_degrees(derivative,reference),
        "aresta_desvio_em_12mm":millimetres(distance(a_tip,ref_tip)),
        "chart_desvio_em_12mm":millimetres(distance(b_tip,ref_tip)),
    }


def closest_segments(a: Vec,b: Vec,c: Vec,d: Vec) -> tuple[float,float,float]:
    """Distância segmento–segmento com candidatos no interior e nas bordas."""
    ab,cd = sub(b,a),sub(d,c)
    ac = sub(a,c)
    aa,bb,abdot = dot(ab,ab),dot(cd,cd),dot(ab,cd)
    determinant = aa*bb - abdot*abdot
    pairs = [(0.0,project_parameter(a,c,d)),(1.0,project_parameter(b,c,d)),
             (project_parameter(c,a,b),0.0),(project_parameter(d,a,b),1.0)]
    if determinant > EPS*aa*bb:
        ad,bd = dot(ab,ac),dot(cd,ac)
        s = (abdot*bd - bb*ad) / determinant
        t = (aa*bd - abdot*ad) / determinant
        if 0 <= s <= 1 and 0 <= t <= 1:
            pairs.append((s,t))
    return min((distance(lerp(a,b,s),lerp(c,d,t)),s,t) for s,t in pairs)


def collision_cases() -> dict:
    c,d = (0.0,0.0,-.055),(0.0,0.0,.055)
    radius = .028
    cases = {
        "limpo": ((-.080,.033,0),(.080,.033,0)),
        "corte-da-capsula": ((-.080,.008,0),(.080,.008,0)),
        "paralelo-interno": ((.019,0,-.11),(.019,0,.11)),
        "contato-tangente": ((-.080,.028,0),(.080,.028,0)),
        "ponto-degenerado": ((.017,0,.005),(.017,0,.005)),
    }
    results = []
    for label, (a,b) in cases.items():
        node_clearance = min(distance(p,lerp(c,d,project_parameter(p,c,d))) for p in (a,b)) - radius
        gap, s, t = closest_segments(a,b,c,d)
        clearance = gap-radius
        results.append({"caso":label,"clearance_endpoints_mm":millimetres(node_clearance),
                        "clearance_segmentos_mm":millimetres(clearance), "parametros_mais_proximos":[round(s,7),round(t,7)],
                        "penetra_endpoints":node_clearance < -EPS,"penetra_segmentos":clearance < -EPS})
    # Centro da mecha percorre de um lado a outro entre dois passos discretos.
    discrete = []
    for time in (0.0,.5,1.0):
        x = -.065 + .13*time
        clearance, _,_ = closest_segments((x,-.08,0),(x,.08,0),c,d)
        discrete.append(millimetres(clearance-radius))
    # Distância entre mechas é distinta de contato com o corpo.
    a,b = (-.035,0,0),(.035,0,0)
    e,f = (0,-.045,.004),(0,.045,.004)
    gap,s,t = closest_segments(a,b,e,f)
    node_gaps = [distance(p,q) for p in (a,b) for q in (e,f)]
    return {"raio_capsula_mm":millimetres(radius),"estatico":results,"frames_0_05_1_clearance_mm":discrete,
            "tunelamento_em_0_1":discrete[0]>0 and discrete[2]>0 and discrete[1]<0,
            "mecha_mecha":{"clearance_segmentos_mm":millimetres(gap-.006), "clearance_endpoints_mm":millimetres(min(node_gaps)-.006),
                           "parametros_mais_proximos":[s,t],"raios_somados_mm":6}}


def run() -> dict:
    old = mesh(False)
    new = mesh(True)
    new_sorted = mesh(True, permute=False)
    anchors = build_anchors(old)
    evidence = []
    for anchor in anchors:
        expected = position(anchor.key,anchor.uv,True)
        face_index = new[anchor.face_index]
        face_nn, nearest_bary = nearest(new,anchor.old_world)
        face_b, bary_b, status = remap(new,anchor,"1")
        face_sorted, bary_sorted, _ = remap(new_sorted,anchor,"1")
        assert status == "ok" and face_b is not None and bary_b is not None
        assert face_sorted == face_b and bary_sorted == bary_b
        posed = []
        for t in (0.25,.5,.75,1.0):
            expected_pose = pose(anchor.key,anchor.uv,expected,t)
            posed.append(millimetres(distance(expected_pose,face_b.at(bary_b,t))))
        mobile_weight = sum(w*skin_weight(face_b.key, uv) for w, uv in zip(bary_b, face_b.chart_points))
        evidence.append({
            "id":anchor.identifier,"tipo":anchor.cloth_or_hair,"chart":anchor.key,"chart_uv":anchor.uv,
            "uv_atlas_revisao_antiga":atlas_uv(anchor.key,anchor.uv,False),
            "uv_atlas_revisao_nova":atlas_uv(anchor.key,anchor.uv,True),
            "A_indice":{"chart_certo":face_index.key==anchor.key,
                        "erro_mm":millimetres(distance(expected,face_index.at(anchor.old_bary)))},
            "A_proximidade":{"chart_certo":face_nn.key==anchor.key,"lado_certo":face_nn.key[1]==anchor.key[1],
                             "erro_mm":millimetres(distance(expected,face_nn.at(nearest_bary)))},
            "B_chart":{"chart_certo":face_b.key==anchor.key,"erro_mm":millimetres(distance(expected,face_b.at(bary_b))),
                       "erro_poses_mm":posed,"face":face_b.face_id,"barycentrica":tuple(round(x,8) for x in bary_b),
                       "pesos_interpolados":[round(mobile_weight,8), round(1 - mobile_weight,8)]},
            "orientacao":frame_test(face_b,bary_b,anchor),
        })
    target = anchors[5]  # Franja esquerda junto à borda do domínio.
    interior = next(a for a in anchors if a.key==FRANJA_E and min(remap(new,a,"1")[1]) > 1e-5)
    interior_face,_,_ = remap(new,interior,"1")
    overlap = Face("copia-sobreposta",interior_face.key,interior_face.chart_points,interior_face.points)
    edge_anchor = anchors[5]
    edge_face, _, _ = remap(new, edge_anchor, "1")
    shifted_edge = Face("borda-duplicada", edge_face.key, edge_face.chart_points,
                        tuple(add(point, (0., .008, 0.)) for point in edge_face.points))
    negatives = {
        "chart_removido":remap(mesh(True,variant="chart_removed"),target,"1")[2],
        "dominio_reduzido":remap(mesh(True,variant="domain_cut"),target,"1")[2],
        "face_colapsada":remap(mesh(True,variant="flat"),target,"1")[2],
        "versao_incompativel":remap(new,target,"2")[2],
        "charts_sobrepostos":remap(new+[overlap],interior,"1")[2],
        "borda_descontinua":remap(new+[shifted_edge],edge_anchor,"1")[2],
    }
    methods = ("A_indice","A_proximidade","B_chart")
    summary = {m:{"chart_certo":sum(row[m]["chart_certo"] for row in evidence),
                  "erro_maximo_mm":max(row[m]["erro_mm"] for row in evidence),
                  "erro_medio_mm":round(sum(row[m]["erro_mm"] for row in evidence) / len(evidence),7)}
               for m in methods}
    summary["B_chart"]["erro_maximo_poses_mm"] = max(max(row["B_chart"]["erro_poses_mm"]) for row in evidence)
    summary["A_proximidade"]["lado_errado"] = sum(not row["A_proximidade"]["lado_certo"] for row in evidence)
    orientation = {f"max_{field}":max(r["orientacao"][field] for r in evidence) for field in evidence[0]["orientacao"]}
    collision = collision_cases()
    gates = {
        "24_ancoras_sem_troca_de_chart":summary["B_chart"]["chart_certo"]==24,
        "baselines_detectam_regressao":all(summary[m]["chart_certo"]<24 for m in methods[:-1]),
        "erro_repouso_abaixo_025mm":summary["B_chart"]["erro_maximo_mm"]<.25,
        "erro_poses_abaixo_08mm":summary["B_chart"]["erro_maximo_poses_mm"]<.8,
        "barycentrica_finitas_consistentes":all(abs(sum(r["B_chart"]["barycentrica"])-1)<1e-7 and min(r["B_chart"]["barycentrica"])>=-1e-7 for r in evidence),
        "pesos_finitos_normalizados":all(abs(sum(r["B_chart"]["pesos_interpolados"])-1)<1e-7 and min(r["B_chart"]["pesos_interpolados"])>=-1e-7 for r in evidence),
        "atlas_reempacotado_nos_24":all(r["uv_atlas_revisao_antiga"]!=r["uv_atlas_revisao_nova"] for r in evidence),
        "seis_falhas_explicitas":len(set(negatives.values()))==6 and "ok" not in negatives.values(),
        "orientacao_derivada_dentro_de_3_graus":orientation["max_chart_erro_graus"]<3,
        "orientacao_aresta_revela_desvio_maior_que_20_graus":orientation["max_aresta_erro_graus"]>20,
        "capsula_detecta_duas_penetracoes_entre_nos":sum(r["penetra_segmentos"] and not r["penetra_endpoints"] for r in collision["estatico"])==2,
        "tunelamento_temporal_caracterizado":collision["tunelamento_em_0_1"],
        "mechas_intersectam_sem_endpoints_dentro":collision["mecha_mecha"]["clearance_segmentos_mm"]<0<collision["mecha_mecha"]["clearance_endpoints_mm"],
    }
    return {"unidades":"metros internamente e milímetros nas métricas","ambiente":{"python":platform.python_version(),"plataforma":platform.system(),"machine":platform.machine()},
            "malha":{"faces_rev0":len(old),"faces_rev1":len(new),"ordem_rev1_muda_com_seed":528,
                     "permutacao_preserva_saida":True,"amostras_temporais_morph_LBS":[.25,.5,.75,1.]},
            "ancoras":len(evidence),"metodos":summary,"orientacao":orientation,"casos_negativos":negatives,"colisoes":collision,"gates":gates,
            "evidencia_por_ancora":evidence}


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--saida",type=Path,default=Path("resultado.json"))
    args=parser.parse_args()
    result=run()
    args.saida.write_text(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    failures=[key for key, passed in result["gates"].items() if not passed]
    if failures:
        raise SystemExit(f"Falhas: {', '.join(failures)}")
    print(f"{len(result['gates'])} gates passaram. Evidência em {args.saida}")


if __name__=="__main__":
    main()

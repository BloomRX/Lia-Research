"""Reproduce the native comparison, validate outputs independently, record local timings."""
import argparse
from collections import Counter
from copy import deepcopy
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import platform
import statistics
import struct
import subprocess
import sys
import tempfile
import wave
import zlib

HERE = Path(__file__).resolve().parent


def sha(data):
    return hashlib.sha256(data).hexdigest()


def pixels(path):
    raw = path.read_bytes()
    assert raw[:8] == b"\x89PNG\r\n\x1a\n"
    i = 8
    data = bytearray()
    while i < len(raw):
        n = struct.unpack_from(">I",raw,i)[0]
        tag=raw[i+4:i+8]
        chunk=raw[i+8:i+8+n]
        assert zlib.crc32(tag+chunk)==struct.unpack_from(">I", raw,i+8+n)[0]
        if tag == b"IHDR":
            w,h,depth,kind,*adapt = struct.unpack(">IIBBBBB",chunk)
            assert [depth,kind,*adapt] == [8,6,0,0,0]
        if tag == b"IDAT":
            data.extend(chunk)
        i += n + 12
    scanlines = zlib.decompress(data)
    assert len(scanlines)==(w*4+1)*h
    rows = [scanlines[(w*4+1)*j:(w*4+1)*(j+1)] for j in range(h)]
    assert all(row[0] == 0 for row in rows)
    return w,h,[r[1:] for r in rows]


def glb_metrics(path, clip):
    raw = path.read_bytes()
    magic,version,file_len = struct.unpack_from("<4sII",raw)
    assert magic==b"glTF" and version==2 and file_len==len(raw)
    json_len, tag = struct.unpack_from("<I4s",raw,12)
    assert tag == b"JSON"
    doc = json.loads(raw[20:20+json_len])
    bin_len, tag = struct.unpack_from("<I4s",raw,20+json_len)
    assert tag==b"BIN\0" and doc["buffers"][0]["byteLength"]==bin_len
    data = raw[28+json_len:]

    def accessor(number):
        v = doc["accessors"][number]
        item = doc["bufferViews"][v["bufferView"]]
        w = {"SCALAR":1,"VEC3":3,"VEC4":4}[v["type"]]
        fmt, size = {5123:("H",2),5126:("f",4)}[v["componentType"]]
        a = item["byteOffset"]
        b = a+v["count"]*w*size
        assert a%4==0 and b<=len(data) and b-a==item["byteLength"]
        flat = struct.unpack(f"<{w*v['count']}{fmt}",data[a:b])
        return list(zip(*[iter(flat)]*w))

    tris = 0
    positions = []
    for m in doc["meshes"]:
        p, = m["primitives"]
        pos = accessor(p["attributes"]["POSITION"])
        positions.append(pos)
        normals = accessor(p["attributes"]["NORMAL"])
        indices = [r[0] for r in accessor(p["indices"])]
        assert len(indices)%3==0 and max(indices)<len(pos) and len(normals)==len(pos)
        assert all(abs(math.sqrt(sum(a*a for a in row))-1)<1e-6 for row in normals)
        faces = list(zip(*[iter(indices)]*3))
        tris+=len(faces)
        edges=Counter(e for i,j,k in faces for e in ((i,j),(j,k),(k,i)))
        assert all(c == 1 and edges[b,a]==1 for (a,b),c in edges.items())
        assert all(math.dist(pos[i],pos[j])*math.dist(pos[j],pos[k])*math.dist(pos[k],pos[i])>0 for i,j,k in faces)
    anim, = doc["animations"]
    sampler, = anim["samplers"]
    times = [v[0] for v in accessor(sampler["input"])]
    quats = accessor(sampler["output"])
    assert len(times)==len(quats)==clip["frames"] and tris==clip["triangles"]
    expected = Fraction(*clip["tick_seconds"])
    assert all(abs(t-i*expected)<1e-6 for i,t in enumerate(times))
    assert all(abs(sum(x*x for x in r)-1)<1e-6 for r in quats)
    assert all(sum(x*y for x,y in zip(a,b))>0 for a,b in zip(quats,quats[1:]))
    assert len(doc["materials"])==clip["materials"]
    return {"meshParts":len(doc["meshes"]),"triangles":tris,"animationKeys":len(times),
            "positionSha256":sha(json.dumps(positions).encode()),
            "maxTimesErrorSeconds":max(abs(t-i*expected) for i,t in enumerate(times)),
            "bidirectionalEdges":True,"bytes":len(raw)}


def inspect(directory, project):
    report = json.loads((directory/"receipt.json").read_bytes())
    for label,item in report["artifacts"].items():
        payload = (directory/label).read_bytes()
        assert len(payload)==item["bytes"] and sha(payload)==item["sha256"]
    clip = json.loads((directory/"timeline.json").read_bytes())
    frame, sample, sample_rate = (clip["event"][k] for k in ("frame","audioSample","audioRate"))
    tick=Fraction(*clip["tick_seconds"])
    assert tick*frame == Fraction(sample,sample_rate)
    with wave.open(str(directory/"signal.wav")) as s:
        assert s.getframerate()==sample_rate and s.getnchannels()==1 and s.getsampwidth()==2
        assert s.getnframes()==round(tick*clip["frames"]*sample_rate)
        y = struct.unpack(f"<{s.getnframes()}h",s.readframes(s.getnframes()))
    onset=next(i for i,a in enumerate(y) if a)
    assert onset == sample and max(map(abs,y)) < 32767
    w,h,rows=pixels(directory/"atlas.png")
    c=clip["sheet"]
    assert (w,h)==(c["cellPixels"]*c["columns"],c["cellPixels"]*c["rows"])
    used=[]
    for row in range(c["rows"]):
        for col in range(c["columns"]):
            cell=b"".join(r[col*384:(col+1)*384] for r in rows[row*96:(row+1)*96])
            assert min(cell[3::4])==0 and max(cell[3::4])==255
            used.append(sha(cell))
    offset = clip["event"]["spriteColumn"]*384
    accent = bytes(int(project["style"]["accent"][i:i+2],16) for i in (1,3,5))
    flashes=sum(r[i:i+3]==accent and r[i+3]==245 for r in rows[:96] for i in range(offset,offset+384,4))
    assert flashes>64 and c["frames"][clip["event"]["spriteColumn"]]==frame
    pw,ph,poster=pixels(directory/"poster.png")
    assert pw==192 and ph==144 and all(min(r[3::4])==255 for r in poster)
    assert 0.08 < clip["max_abs_angle_rad"] < 0.6
    return {"glb":glb_metrics(directory/"beacon.glb",clip),
            "artifactHashes":report["artifacts"],"spriteCells":len(used),"distinctSpriteCells":len(set(used)),
            "atlasPixels":[w,h],"posterPixels":[pw,ph],"eventFrame":frame,"audioOnsetSample":onset,
            "audioRate":sample_rate,"audioPeakPcm":max(map(abs,y)),"vfxAccentPixelsAtEvent":flashes,
            "springPeakRad":clip["max_abs_angle_rad"]}


def run_variant(name, recipe, output, trials):
    times = []
    memory = []
    all_results = []
    for i in range(trials):
        branch = output/name/f"repeat-{i}"
        args = [sys.executable,"-B",str(HERE/"engine_lab.py"),str(recipe),str(branch)]
        run = subprocess.run(args,check=True,capture_output=True,text=True)
        reported = json.loads(run.stdout)
        assert reported["cache"] == "created"
        parent=branch/reported["revision"]
        checked = inspect(parent,json.loads(recipe.read_text(encoding="utf-8")))
        times.append(reported["elapsed_ms"])
        if "peakProcessRssKiB" in reported:
            memory.append(reported["peakProcessRssKiB"])
        all_results.append({"revision":reported["revision"],**checked})
        if i==0:
            again=json.loads(subprocess.run(args,check=True,capture_output=True,text=True).stdout)
            assert again["cache"]=="verified" and again["revision"]==reported["revision"]
    assert len({json.dumps(x,sort_keys=True) for x in all_results})==1
    p95 = sorted(times)[math.ceil(0.95*len(times))-1]
    return {"evidence":all_results[0],"cpuInternalMs":times,"p50":statistics.median(times),
            "p95NearestRank":p95,"sameBytesPerPlatform":True,"peakProcessRssKiB":memory}


def run(output,trials):
    with tempfile.TemporaryDirectory() as temp:
        temp = Path(temp)
        baseline = json.loads((HERE/"project.json").read_bytes())
        warm = deepcopy(baseline)
        warm["style"].update(accent="#FE7183", primary="#69C5B2", soundHz=630)
        dense = deepcopy(baseline)
        dense["document3d"]["sides"] = 48
        for name,obj in (("style-variant",warm),("dense",dense)):
            (temp/f"{name}.json").write_text(json.dumps(obj),encoding="utf-8")
        recipes = {"procedural":HERE/"project.json","authoredContour":HERE/"authored.json",
                   "styleVariant":temp/"style-variant.json","dense":temp/"dense.json"}
        cases = {name:run_variant(name,r,output,trials) for name,r in recipes.items()}
        core, variant, authored, dense_case = [cases[n]["evidence"] for n in ("procedural","styleVariant","authoredContour","dense")]
        assert core["glb"]["positionSha256"]==variant["glb"]["positionSha256"]
        assert core["glb"]["positionSha256"]!=authored["glb"]["positionSha256"]
        assert core["artifactHashes"]["signal.wav"]==authored["artifactHashes"]["signal.wav"]
        assert core["artifactHashes"]["signal.wav"]!=variant["artifactHashes"]["signal.wav"]
        assert core["artifactHashes"]["poster.png"]!=variant["artifactHashes"]["poster.png"]
        assert core["glb"]["triangles"] < dense_case["glb"]["triangles"]
        bad = deepcopy(baseline)
        bad["timeline"]["event"]["frame"]=-1
        file = temp/"negative.json"
        file.write_text(json.dumps(bad),encoding="utf-8")
        out = output/"invalid"
        reject = subprocess.run([sys.executable,"-B",str(HERE/"engine_lab.py"),str(file),str(out)],capture_output=True)
        assert reject.returncode!=0 and not out.exists()
        report={"system":platform.platform(),"python":platform.python_version(),"gpu":"unused CPU-only",
                "trialsPerVariant":trials,"cases":cases,
                "invalidTimelineRejectedBeforePublishing":True,
                "stylePreservesGeometry":True,"contourPreservesAudio":True,
                "apiCalls":0,"externalApplicationCalls":0}
        (output/"comparison.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        print(json.dumps({name:{"p50":v["p50"],"p95":v["p95NearestRank"],"triangles":v["evidence"]["glb"]["triangles"]} for name,v in cases.items()},indent=2))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("output",type=Path)
    p.add_argument("--trials",type=int,default=7)
    args=p.parse_args()
    run(args.output, args.trials)

"""Original software-rendered Forge research slice. Python 3.11+ stdlib only."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import io
import json
import math
from pathlib import Path
import shutil
import struct
import sys
import tempfile
import time
import wave
import zlib


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, allow_nan=False, sort_keys=True,
                       separators=(",", ":")) + "\n").encode("utf-8")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read_project(path):
    p = json.loads(path.read_text(encoding="utf-8"))
    if p["schemaVersion"] != 1:
        raise ValueError("unsupported project schema")
    g, t, s = p["document3d"], p["timeline"], p["style"]
    if not (g["method"] in {"parametric", "authored"} and type(g["sides"]) is int and
            3 <= g["sides"] <= 96 and 0.1 <= g["radius"] <= 1 and 0.2 <= g["height"] <= 1):
        raise ValueError("geometry out of bounds")
    if not (type(t["frames"]) is int and 2 <= t["frames"] <= 48 and
            type(t["event"]["frame"]) is int and 0 <= t["event"]["frame"] < t["frames"] - 1 and
            1 <= t["fpsNumerator"] <= 120000 and 1 <= t["fpsDenominator"] <= 1002):
        raise ValueError("timeline out of bounds")
    fps = Fraction(t["fpsNumerator"], t["fpsDenominator"])
    if not (12 <= fps <= 60 and 1 <= t["springRate"] <= 12 and 1 <= t["damping"] <= 10):
        raise ValueError("unstable or unsupported timeline")
    for name in ("background", "primary", "accent", "ink"):
        rgb(s[name])
    if not 120 <= s["soundHz"] <= 1600:
        raise ValueError("frequency out of bounds")
    if g["method"] == "authored":
        ring = g["controlRing"]
        if len(ring) != g["sides"] or any(len(v) != 2 or not all(math.isfinite(x) and abs(x) <= 1 for x in v) for v in ring):
            raise ValueError("authored control ring out of bounds")
        # The demo triangulates rings as a fan. The input must surround the origin in CCW order.
        if any(cross2(ring[i], ring[(i + 1) % len(ring)]) <= 0.001 for i in range(len(ring))):
            raise ValueError("ring must be counterclockwise around the origin")
        turns = sum(math.atan2(cross2(a, b), a[0] * b[0] + a[1] * b[1])
                    for a, b in zip(ring, ring[1:] + ring[:1]))
        if not math.isclose(turns, math.tau, abs_tol=1e-6):
            raise ValueError("ring winds more than once")
    return p


def rgb(color):
    if not isinstance(color, str) or len(color) != 7 or color[0] != "#":
        raise ValueError("expected sRGB hex color")
    return tuple(int(color[i:i+2], 16) for i in (1, 3, 5))


def linear(v):
    value = v / 255
    return value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4


def srgb(value):
    level = 12.92 * value if value <= 0.0031308 else 1.055 * value ** (1 / 2.4) - 0.055
    return max(0, min(255, round(255 * level)))


def cross2(a, b):
    return a[0] * b[1] - a[1] * b[0]


@dataclass(frozen=True)
class Part:
    name: str
    points: list
    triangles: list
    material: int
    offset: tuple = (0, 0, 0)


def prism(name, ring, y0, y1, material, offset=(0, 0, 0)):
    n = len(ring)
    verts = [(x, y, z) for y in (y0, y1) for x, z in ring]
    faces = []
    for i in range(n):
        j = (i + 1) % n
        faces.extend([(i, i+n, j+n), (i, j+n, j)])
    for k in range(1, n - 1):
        faces.extend([(0, k, k+1), (n, n+k+1, n+k)])
    return Part(name, verts, faces, material, offset)


def geometry(p):
    g = p["document3d"]
    n, r, h = g["sides"], g["radius"], g["height"]
    direction = [(math.cos(math.tau*i/n), math.sin(math.tau*i/n)) for i in range(n)]
    outer = g["controlRing"] if g["method"] == "authored" else [(r*x, r*z) for x,z in direction]
    head = [(r*0.62*x, r*0.62*z) for x,z in direction]
    flag = [(0.08, -0.12), (0.57, -0.11), (0.66, 0.04), (0.28, 0.13), (0.08, 0.07)]
    return [
        prism("pedestal", outer, 0, h, 0),
        prism("lantern", head, h, h+0.34, 1),
        prism("signalFin", flag, 0, 0.12, 1, (0, h+0.35, 0)),
    ]


def phase(p):
    t = p["timeline"]
    tick = Fraction(t["fpsDenominator"], t["fpsNumerator"])
    angle = speed = 0.0
    frame0 = t["event"]["frame"]
    samples = []
    for frame in range(t["frames"]):
        if frame == frame0:
            speed = 5.5
        samples.append(angle)
        for _ in range(4):
            acceleration = -(t["springRate"] ** 2)*angle - t["damping"]*speed
            speed += acceleration*float(tick/4)
            angle += speed*float(tick/4)
    return tick, samples


class Glb:
    def __init__(self):
        self.doc = {"asset": {"version":"2.0", "generator":"Lia Research native lab"},
                    "bufferViews":[], "accessors":[], "meshes":[], "nodes":[], "animations":[]}
        self.buffer = bytearray()

    def add(self, values, kind, width, target=None, bounds=False):
        self.buffer.extend(b"\0" * (-len(self.buffer) % 4))
        offset = len(self.buffer)
        flat = [n for item in values for n in item]
        fmt, component = {"f":("f",5126), "H":("H",5123)}[kind]
        self.buffer.extend(struct.pack(f"<{len(flat)}{fmt}", *flat))
        view = {"buffer":0, "byteOffset":offset, "byteLength":len(self.buffer)-offset}
        if target is not None:
            view["target"] = target
        a = {"bufferView":len(self.doc["bufferViews"]), "componentType":component,
             "count":len(values), "type":{1:"SCALAR",3:"VEC3",4:"VEC4"}[width]}
        if bounds:
            a["min"] = [min(row[k] for row in values) for k in range(width)]
            a["max"] = [max(row[k] for row in values) for k in range(width)]
        self.doc["bufferViews"].append(view)
        self.doc["accessors"].append(a)
        return len(self.doc["accessors"]) - 1

    def finish(self):
        self.buffer.extend(b"\0" * (-len(self.buffer) % 4))
        self.doc["buffers"] = [{"byteLength":len(self.buffer)}]
        d = encoded(self.doc)
        d += b" " * (-len(d)%4)
        body = struct.pack("<I4s",len(d),b"JSON")+d + struct.pack("<I4s",len(self.buffer),b"BIN\0")+self.buffer
        return struct.pack("<4sII",b"glTF",2,len(body)+12)+body


def glb(parts, colors, tick, angles):
    g = Glb()
    mat0, mat1 = [[linear(v) for v in c] for c in colors]
    g.doc["materials"] = [
        {"name":"CoatedMetal", "pbrMetallicRoughness":{"baseColorFactor":mat0+[1],"metallicFactor":0.2,"roughnessFactor":0.7}},
        {"name":"Lamp", "pbrMetallicRoughness":{"baseColorFactor":mat1+[1],"metallicFactor":0,"roughnessFactor":0.55},
         "emissiveFactor":[v*0.65 for v in mat1]}
    ]
    for part in parts:
        pos = g.add(part.points,"f",3,34962,True)
        faces = [(i,) for t in part.triangles for i in t]
        normal = [list(p) for p in vertex_normals(part)]
        norm = g.add(normal, "f", 3, 34962)
        idx = g.add(faces,"H",1,34963)
        g.doc["nodes"].append({"name":part.name, "mesh":len(g.doc["meshes"]), "translation":part.offset})
        g.doc["meshes"].append({"primitives":[{"attributes":{"POSITION":pos,"NORMAL":norm},
                                                "indices":idx,"material":part.material}]})
    timeline = g.add([(float(i*tick),) for i in range(len(angles))],"f",1,bounds=True)
    rotation = g.add([(0,math.sin(a/2),0,math.cos(a/2)) for a in angles],"f",4)
    g.doc["animations"] = [{"name":"BeaconSignal", "samplers":[{"input":timeline,"output":rotation,"interpolation":"LINEAR"}],
                            "channels":[{"sampler":0,"target":{"node":2,"path":"rotation"}}]}]
    g.doc["scenes"] = [{"nodes":[0,1,2]}]
    g.doc["scene"] = 0
    return g.finish()


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))


def normal(a,b,c):
    x,y,z = sub(b,a)
    u,v,w = sub(c,a)
    return y*w-z*v, z*u-x*w, x*v-y*u


def normalized(p):
    l = math.sqrt(sum(v*v for v in p))
    if l == 0:
        raise ValueError("degenerate normal")
    return tuple(v/l for v in p)


def vertex_normals(part):
    normals = [[0,0,0] for _ in part.points]
    for face in part.triangles:
        n = normal(*(part.points[i] for i in face))
        for i in face:
            for axis in range(3):
                normals[i][axis] += n[axis]
    return [normalized(n) for n in normals]


def png(width, height, pixels):
    def block(name,data):
        return struct.pack(">I",len(data))+name+data+struct.pack(">I",zlib.crc32(name+data))
    stride = width*4
    payload = b"".join(b"\0"+pixels[y*stride:(y+1)*stride] for y in range(height))
    return (b"\x89PNG\r\n\x1a\n"+block(b"IHDR",struct.pack(">IIBBBBB",width,height,8,6,0,0,0))
            +block(b"sRGB",b"\0")+block(b"IDAT",zlib.compress(payload,9))+block(b"IEND",b""))


def rotate_xz(x,z,a):
    return x*math.cos(a)-z*math.sin(a), x*math.sin(a)+z*math.cos(a)


def software_frame(parts, colors, direction, angle, burst, size=96):
    pixels = bytearray(size*size*4)
    depths = [float("-inf")] * (size*size)
    for part in parts:
        pp = []
        for x,y,z in part.points:
            if part.name == "signalFin":
                # Positive glTF Y rotation maps +X towards -Z.
                x,z = rotate_xz(x,z,-angle)
            x,z = rotate_xz(x+part.offset[0],z+part.offset[2],direction)
            y += part.offset[1]
            pp.append((size/2+39*x, size*0.78-38*y+12*z, z+0.35*y))
        for face in part.triangles:
            a,b,c = (pp[i] for i in face)
            delta = cross2(sub(b[:2],a[:2]),sub(c[:2],a[:2]))
            if abs(delta)<1e-9:
                continue
            direction_n = normalized(normal(a,b,c))
            shade = 0.63+0.37*abs(direction_n[1]*0.8-direction_n[2]*0.6)
            material = tuple(srgb(linear(v)*shade) for v in colors[part.material]) + (255,)
            lo_x,hi_x = max(0,math.floor(min(a[0], b[0], c[0]))), min(size-1,math.ceil(max(a[0], b[0], c[0])))
            lo_y,hi_y = max(0,math.floor(min(a[1], b[1], c[1]))), min(size-1,math.ceil(max(a[1], b[1], c[1])))
            for sy in range(lo_y,hi_y+1):
                for sx in range(lo_x,hi_x+1):
                    x,y = sx+0.5-a[0],sy+0.5-a[1]
                    u = (x*(c[1]-a[1])-y*(c[0]-a[0]))/delta
                    v = ((b[0]-a[0])*y-(b[1]-a[1])*x)/delta
                    if u < 0 or v < 0 or u+v > 1:
                        continue
                    z = a[2]+u*(b[2]-a[2])+v*(c[2]-a[2])
                    idx = sy*size+sx
                    if z > depths[idx]:
                        depths[idx] = z
                        pixels[idx*4:idx*4+4] = bytes(material)
    if 0 <= burst <= 5:
        for i in range(10):
            turn = math.tau*i/10 + direction
            radius = 13+3*burst
            center = (round(size/2+radius*math.cos(turn)), round(size*0.35+radius*math.sin(turn)))
            for sy in range(center[1]-1,center[1]+2):
                for sx in range(center[0]-1,center[0]+2):
                    if 0 <= sx < size and 0 <= sy < size:
                        k = (sy*size+sx)*4
                        pixels[k:k+4] = bytes(colors[1]+(max(60,245-30*burst),))
    return pixels


def sheet(frames, columns, rows, size=96):
    width = size*columns
    dest = bytearray(width*size*rows*4)
    for i, block in enumerate(frames):
        bx,by = (i%columns)*size,(i//columns)*size
        for y in range(size):
            start = (width*(by+y)+bx)*4
            dest[start:start+size*4] = block[y*size*4:(y+1)*size*4]
    return png(width,rows*size,dest)


def poster(style, frame, size=96):
    w,h = 192,144
    bg,ink,accent = [rgb(style[key]) for key in ("background","ink","accent")]
    canvas = bytearray(bytes(bg+(255,))*w*h)
    # Original raster UI-independent illustration. Design uses a two-tone horizon, halo and amber marks.
    for y in range(h):
        for x in range(w):
            dx, dy = x-96, y-60
            k = (y*w+x)*4
            if 39**2 <= dx*dx+dy*dy <= 41**2:
                canvas[k:k+4] = bytes(ink+(255,))
            if 122 <= y <= 127 and (x<84 or x>108):
                canvas[k:k+4] = bytes(accent+(255,))
            if 58 <= x < 58+size and 24 <= y < 24+size:
                src = ((y-24)*size + x-58)*4
                rgba = frame[src:src+4]
                a = rgba[3]
                if a != 0:
                    canvas[k:k+3] = bytes(srgb((linear(f)*a+linear(b)*(255-a))/255) for f,b in zip(rgba[:3],canvas[k:k+3]))
    return png(w,h,canvas)


def audio(style,tick,frames,event):
    rate = 48000
    start = round(tick*event*rate)
    count = round(tick*frames*rate)
    gain = style["soundHz"]
    data = []
    for i in range(count):
        if i<start:
            data.append(0)
            continue
        t = (i-start)/rate
        envelope = min(1, (i-start+1)/96)*math.exp(-9*t)
        value = envelope*(0.52*math.sin(math.tau*gain*t+0.2)+0.16*math.sin(math.tau*gain*2.02*t))
        data.append(round(32767*value))
    output = io.BytesIO()
    with wave.open(output,"wb") as f:
        f.setparams((1,2,rate,count,"NONE","not compressed"))
        f.writeframes(struct.pack(f"<{count}h",*data))
    return output.getvalue(), start, max(abs(i) for i in data)


def compile_project(p):
    stamp = time.perf_counter()
    parts = geometry(p)
    tick, angles = phase(p)
    style = p["style"]
    event_frame = p["timeline"]["event"]["frame"]
    event_id = p["timeline"]["event"]["id"]
    colors = [rgb(style[k]) for k in ("primary","accent")]
    audio_bytes, sample, peak = audio(style,tick,len(angles),event_frame)
    chosen = sorted({0, event_frame, min(len(angles)-1,event_frame+2), min(len(angles)-1,event_frame+4), len(angles)-1})
    game_frames = [software_frame(parts,colors,d,angles[f],f-event_frame)
                   for d in (0,math.pi/2,math.pi,3*math.pi/2) for f in chosen]
    clip = {"tick_seconds":[tick.numerator,tick.denominator],"frames":len(angles),
            "max_abs_angle_rad":max(abs(a) for a in angles),
            "event":{"id":event_id,"frame":event_frame,"audioSample":sample,
                     "audioRate":48000,"spriteColumn":chosen.index(event_frame)},
            "sheet":{"columns":len(chosen),"rows":4,"cellPixels":96,"frames":chosen,"anchorPixels":[48,75]},
            "peak_pcm":peak,"geometry_method":p["document3d"]["method"],
            "triangles":sum(len(x.triangles) for x in parts),"materials":len(colors)}
    data = {
        "beacon.glb":glb(parts,colors,tick,angles),
        "atlas.png":sheet(game_frames,len(chosen),4),
        "poster.png":poster(style,game_frames[chosen.index(event_frame)]),
        "signal.wav":audio_bytes,
        "timeline.json":encoded(clip),
    }
    return data, clip, (time.perf_counter()-stamp)*1000


def build(project, out):
    p = read_project(project)
    files, clip, duration = compile_project(p)
    revision = digest(encoded(p))
    out.mkdir(parents=True,exist_ok=True)
    receipt = {"schemaVersion":1,"projectId":p["projectId"],"revision":revision,
               "sources":{"project.sha256":digest(project.read_bytes())},
               "references":{"geometry":p["document3d"]["assetId"],"event":p["timeline"]["event"]["id"]},
               "artifacts":{name:{"sha256":digest(data),"bytes":len(data)} for name,data in sorted(files.items())}}
    destination = out/revision
    if destination.exists():
        previous = json.loads((destination/"receipt.json").read_bytes())
        if previous["revision"] != revision or previous["artifacts"] != receipt["artifacts"] or any(
            digest((destination/name).read_bytes()) != info["sha256"] for name,info in previous["artifacts"].items()
        ):
            raise ValueError("published revision failed verification")
        return {"revision":revision,"cache":"verified","elapsed_ms":duration,"clip":clip}
    temporary = Path(tempfile.mkdtemp(prefix=".stage-",dir=out))
    try:
        for name,data in files.items():
            (temporary/name).write_bytes(data)
        (temporary/"receipt.json").write_bytes(encoded(receipt))
        temporary.rename(destination)
    finally:
        if temporary.exists():
            shutil.rmtree(temporary)
    return {"revision":revision,"cache":"created","elapsed_ms":duration,"clip":clip}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("project",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = build(args.project,args.output)
    if sys.platform.startswith("linux"):
        import resource
        report["peakProcessRssKiB"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps(report,ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()

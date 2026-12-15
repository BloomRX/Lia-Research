// Two fixture treatments on the unchanged RasterRig compositor. Nothing is installed or exported to a product.
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { performance } from 'node:perf_hooks';
import assert from 'node:assert/strict';

const [forge, fixture, out] = process.argv.slice(2).map(path => resolve(path));
const sum = bytes => createHash('sha256').update(bytes).digest('hex');
const pins = {
  'shared/imaging/core.mjs': '042772d198fbb738d50bed8ef9fa50acd0979449aa7eaddd734f5dcf024834d9',
  'shared/forge-engine/raster-rig.mjs': '38a2f4934cb6d89886fde70de2b534f7a385ab63f14b29cbc4fac416d83226ed',
  'shared/forge-engine/raster-groups.mjs': 'af9bc9b6bf7b6c5f1c6e1da05f506d2bc36170cd99ad1b463551ed28bea915a3',
};
for (const [path, expected] of Object.entries(pins)) {
  assert.equal(sum(readFileSync(resolve(forge, path))), expected);
}
const { composeLayers, applyMaskedPatch } = await import(pathToFileURL(resolve(forge, 'shared/imaging/core.mjs')));
const { composeRigFrame, rigWorld, rasterRigIssue } = await import(pathToFileURL(resolve(forge, 'shared/forge-engine/raster-rig.mjs')));
const data = JSON.parse(readFileSync(resolve(fixture, 'fixture.json'), 'utf8'));
const [width, height] = data.size;
const raw = name => new Uint8ClampedArray(readFileSync(resolve(fixture, 'raw', name + '.rgba')));
const image = name => ({ width, height, rgba: raw(name) });
const parts = data.arm.map(([layerId, pivot], index) => ({
  layerId, pivot, parent: index ? data.arm[index - 1][0] : null,
  keys: data.keys.map(key => ({ timeMs: key[0], rotationDeg: key[index + 1], translate: [0, 0] })),
}));
const layers = [];
const art = new Map();
for (const id of data.order) {
  const eye = /^(?:White|Iris|Lash)([RL])$/.exec(id);
  const mergedId = eye ? 'Eye' + eye[1] : id;
  if (art.has(mergedId)) continue;
  const imageList = eye ? ['White', 'Iris', 'Lash'].map(kind => image(kind + eye[1])) : [image(id)];
  layers.push({ id: mergedId, label: mergedId, visible: true, opacity: 1 });
  art.set(mergedId, composeLayers(imageList, { width, height }));
}
assert.ok(layers.length <= 12);
const document = { width, height, layers, rig: {
  parts, clip: { durationMs: data.durationMs, fps: data.fps, loop: false },
} };
assert.equal(rasterRigIssue(document), '');
const frames = Array.from({ length: 31 }, (_, n) => n * 1000 / 30);
const source = raw('Source');
const artA = new Map(art);
artA.set('Torso', image('TorsoVisible'));
const hidden = readFileSync(resolve(fixture, 'raw', 'HiddenTorso.mask'));

function differentPixels(left, right) {
  let different = 0;
  for (let i = 0; i < left.length; i += 4) {
    if (left[i] !== right[i] || left[i + 1] !== right[i + 1] ||
        left[i + 2] !== right[i + 2] || left[i + 3] !== right[i + 3]) different++;
  }
  return different;
}

function render(material) {
  const started = performance.now();
  const bytes = frames.map(time => composeRigFrame(document, item => material.get(item.id), time).rgba);
  return { bytes, wallMs: Math.round((performance.now() - started) * 1000) / 1000 };
}
const A = render(artA);
const C = render(art);
const middle = 15;
const changes = Array.from(hidden, (value, i) => value && A.bytes[middle][i * 4 + 3] === 0 &&
  C.bytes[middle][i * 4 + 3] > 0);
const torsoRevealed = changes.filter(Boolean).length;

const patch = new Uint8ClampedArray(width * height * 4);
const stencil = new Uint8Array(width * height);
for (let i = 0; i < stencil.length; i++) patch.set([210, 70, 240, 255], i * 4);
for (let y = 96; y <= 98; y++) for (let x = 85; x <= 87; x++) stencil[y * width + x] = 255;
const originalBadge = art.get('Badge');
const badgeBefore = sum(originalBadge.rgba);
const edited = applyMaskedPatch(originalBadge, { width, height, rgba: patch }, stencil);
assert.equal(sum(originalBadge.rgba), badgeBefore);
const patchedArt = new Map(art);
patchedArt.set('Badge', edited);
const patched = composeRigFrame(document, item => patchedArt.get(item.id), 0).rgba;
let outside = 0;
for (let i = 0; i < stencil.length; i++) {
  if (stencil[i]) continue;
  if (differentPixels(patched.subarray(i * 4, i * 4 + 4), source.subarray(i * 4, i * 4 + 4))) outside++;
}
const report = {
  engine_sha256: pins, count: frames.length, duration_ms: data.durationMs, layers_in_native_test: layers.length,
  visible_source_sha256: sum(source),
  A: { neutral_diff: differentPixels(source, A.bytes[0]), end_diff: differentPixels(A.bytes[0], A.bytes.at(-1)),
    peak_rgba_sha256: sum(A.bytes[middle]),
    max_frame_step_changed_pixels: Math.max(...A.bytes.slice(1).map((f, idx) => differentPixels(f, A.bytes[idx]))) },
  C: { neutral_diff: differentPixels(source, C.bytes[0]), end_diff: differentPixels(C.bytes[0], C.bytes.at(-1)),
    peak_rgba_sha256: sum(C.bytes[middle]),
    max_frame_step_changed_pixels: Math.max(...C.bytes.slice(1).map((f, idx) => differentPixels(f, C.bytes[idx]))),
    pixels_of_revealed_torso_recovered_vs_A: torsoRevealed,
    patch_inside_changed: differentPixels(patched, source) - outside, patch_outside_changed: outside,
    original_badge_sha256: badgeBefore, original_preserved: sum(originalBadge.rgba) === badgeBefore },
};
assert.equal(report.A.neutral_diff + report.C.neutral_diff + report.A.end_diff + report.C.end_diff, 0);
assert.equal(outside, 0);
assert.equal(report.C.patch_inside_changed, 9);
assert.ok(torsoRevealed > 0);

const matrix = rigWorld(document.rig, frames[middle]).get('Palm');
const [x, y] = data.tip;
const [a, b, c, d, e, f] = matrix;
report.tip_peak = [a * x + c * y + e, b * x + d * y + f].map(v => Math.round(v * 1e6) / 1e6);
writeFileSync(resolve(out, 'A-peak.rgba'), A.bytes[middle]);
writeFileSync(resolve(out, 'C-peak.rgba'), C.bytes[middle]);
writeFileSync(resolve(out, 'C-patched.rgba'), patched);
const metrics = { A_wall_ms: A.wallMs, C_wall_ms: C.wallMs, node: process.version, process_max_rss_kib: process.resourceUsage().maxRSS };
console.log(JSON.stringify({ report, metrics }, null, 2));

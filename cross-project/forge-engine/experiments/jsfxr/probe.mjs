import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import vm from 'node:vm';

const sha256 = (bytes) => createHash('sha256').update(bytes).digest('hex');
const sources = {
  'riffwave.js': 'ab3cea2bd157746d7b01b440a38d1eefc0c7b3bcb464b5aa80ccbd66be4daaec',
  'sfxr.js': '6095a6358e654bc3ffd55d9ccecf694f187953d78b1391ee2823a6fcb92551c5',
};
assert.ok(process.argv[2], 'Provide the inspected upstream source directory');
const bytes = Object.entries(sources).map(([file, digest]) => {
  const body = readFileSync(join(process.argv[2], file));
  assert.equal(sha256(body), digest, file);
  return [file, body.toString('utf8')];
});

function render(seed) {
  const context = vm.createContext({ seed }, { codeGeneration: { strings: false, wasm: false } });
  for (const [filename, source] of bytes) {
    vm.runInContext(source, context, { filename, timeout: 1000 });
  }
  return Buffer.from(vm.runInContext(`
    Math.random = () => {
      seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
      return seed / 4294967296;
    };
    const params = new Params();
    Object.assign(params, {wave_type: 3, p_env_sustain: 0.16, p_env_decay: 0.24, sample_size: 16});
    jsfxr.sfxr.toWave(params).wav;
  `, context, { timeout: 1000 }));
}

const wav = render(1);
assert.deepEqual(wav, render(1));
assert.notDeepEqual(wav, render(2));
assert.equal(wav.toString('ascii', 0, 4), 'RIFF');
assert.equal(wav.toString('ascii', 8, 12), 'WAVE');
assert.equal(wav.readUInt16LE(20), 1);
assert.equal(wav.readUInt16LE(22), 1);
assert.equal(wav.readUInt32LE(24), 44100);
assert.equal(wav.readUInt16LE(34), 16);
assert.equal(wav.readUInt32LE(40), wav.length - 44);
assert.ok(wav.subarray(44).some((sample) => sample !== 0));
console.log(JSON.stringify({ node: process.version, bytes: wav.length, frames: (wav.length - 44) / 2, sha256: sha256(wav), repeat: 'PASS', changedSeed: 'PASS' }));

// Reconstructs the synthetic two-tone lip-core test recorded in 07A.
import assert from 'node:assert/strict';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const [modulePath] = process.argv.slice(2);
assert.ok(modulePath, 'usage: node keshin_lip_fixture.mjs /path/to/js/lipsync.js');
const { createLipCore } = await import(pathToFileURL(resolve(modulePath)).href);

const settings = { gate: 0.012, gain: 1, scale: 1.15, centers: null, sens: 1 };
const oscillatorHz = [780, 1250];
const peakAmplitude = 0.2;
const signalSteps = 60;
const stepSeconds = 1 / 60;
const closedBelow = 0.01;
const results = [];

for (const sampleRate of [44100, 48000]) {
  const { buf, step } = createLipCore(settings, sampleRate);
  const initial = step(stepSeconds);
  assert.equal(initial.vol, 0);
  assert.equal(initial.ok, false);
  const initialSilence = { volume: initial.vol, detected: initial.ok };

  let state;
  for (let frame = 1; frame <= signalSteps; frame++) {
    const windowStart = Math.round(frame * stepSeconds * sampleRate) - buf.length;
    for (let i = 0; i < buf.length; i++) {
      const time = (windowStart + i) / sampleRate;
      const first = Math.sin(2 * Math.PI * oscillatorHz[0] * time);
      const second = Math.sin(2 * Math.PI * oscillatorHz[1] * time);
      buf[i] = peakAmplitude * (first + second);
    }
    state = step(stepSeconds);
  }

  const formantsHz = [state.rf1, state.rf2];
  const volume = state.vol;
  const rms = state.rms;
  assert.deepEqual(formantsHz, [770, 1250]);
  assert.ok(state.ok && volume > 0.99, 'two-tone signal must open the mouth');

  buf.fill(0);
  let closingSteps = 0;
  while (state.vol >= closedBelow && closingSteps < signalSteps) {
    state = step(stepSeconds);
    closingSteps++;
  }
  assert.equal(closingSteps, 21);
  assert.ok(state.vol < closedBelow);
  assert.equal(state.ok, false);
  assert.deepEqual([state.rf1, state.rf2], [0, 0]);

  results.push({
    sample_rate_hz: sampleRate,
    window_samples: buf.length,
    initial_silence: initialSilence,
    tone: { formants_hz: formantsHz, volume, rms },
    release: { steps: closingSteps, ms: closingSteps * stepSeconds * 1000, volume: state.vol },
  });
}

console.log(JSON.stringify({
  oscillator_hz: oscillatorHz,
  peak_amplitude_per_oscillator: peakAmplitude,
  signal_steps: signalSteps,
  step_seconds: stepSeconds,
  closed_below: closedBelow,
  settings,
  results,
}, null, 2));

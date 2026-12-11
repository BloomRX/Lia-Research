import assert from 'node:assert/strict';
import { readFile, readdir } from 'node:fs/promises';
import { createRequire } from 'node:module';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const [dependencyRoot, reportDirectory] = process.argv.slice(2);
const require = createRequire(resolve(dependencyRoot,'package.json'));
const validator = require('gltf-validator');
const { GLTFLoader } = await import(pathToFileURL(require.resolve('three/addons/loaders/GLTFLoader.js')));
const { AnimationMixer, Vector3, REVISION } = await import(pathToFileURL(resolve(require.resolve('three'), '..', 'three.module.js')).href);
const loader = new GLTFLoader();
const cases = {};
for (const name of ['procedural','authoredContour','styleVariant','dense']) {
  const scope = resolve(reportDirectory,name,'repeat-0');
  const ids = await readdir(scope);
  assert.equal(ids.length,1);
  const directory = resolve(scope,ids[0]);
  const asset = await readFile(resolve(directory,'beacon.glb'));
  const check = await validator.validateBytes(new Uint8Array(asset),{uri:name+'.glb'});
  assert.equal(check.issues.numErrors,0,JSON.stringify(check.issues.messages));
  assert.equal(check.issues.numWarnings,0,JSON.stringify(check.issues.messages));
  const gltf = await loader.parseAsync(asset.buffer.slice(asset.byteOffset,asset.byteOffset+asset.byteLength),'');
  const meshes = gltf.scene.children.filter(node=>node.isMesh);
  assert.equal(meshes.length,3);
  const fin = gltf.scene.getObjectByName('signalFin');
  const modelAnimation = gltf.animations[0];
  const player = new AnimationMixer(gltf.scene);
  player.clipAction(modelAnimation).play();
  player.setTime(0.25);
  const atEvent = new Vector3(1,0,0).applyQuaternion(fin.quaternion);
  player.setTime(0.375);
  const afterEvent = new Vector3(1,0,0).applyQuaternion(fin.quaternion);
  assert.ok(Math.abs(atEvent.z) < 1e-6);
  assert.ok(Math.abs(afterEvent.z) > 0.15);
  cases[name] = {errors:check.issues.numErrors,warnings:check.issues.numWarnings,parts:meshes.length,
    eventAngleRad:Math.atan2(-atEvent.z,atEvent.x),
    afterEventAngleRad:Math.atan2(-afterEvent.z,afterEvent.x)};
}
console.log(JSON.stringify({threeRevision:REVISION,cases},null,2));

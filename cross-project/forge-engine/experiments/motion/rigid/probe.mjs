import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { mkdirSync, writeFileSync } from "node:fs";
import { platform, arch } from "node:os";
import { join } from "node:path";
import RAPIER from "@dimforge/rapier3d-deterministic-compat";
import initJolt from "jolt-physics/wasm-compat";

const STEPS = 240;
const DT = 1 / 120;
const radius = 0.25;
const height = 1.5;
const gravity = -9.81;
const signature = (value) => createHash("sha256").update(JSON.stringify(value)).digest("hex");
const round = (value) => Number(value.toFixed(7));

function runDynamics(solver) {
  const result = [];
  const stepTimesUs = [];
  let firstContact = null;
  for (let step = 1; step <= STEPS; step++) {
    const start = performance.now();
    solver.step();
    stepTimesUs.push((performance.now() - start) * 1000);
    const isContact = solver.contact();
    if (isContact && firstContact === null) firstContact = step;
    result.push(round(solver.y()));
  }

  const finalHeight = result.at(-1);
  const minHeight = Math.min(...result);
  assert.ok(firstContact > 1 && firstContact < STEPS);
  assert.ok(Math.abs(finalHeight - radius) < 0.015);
  assert.ok(minHeight > 0.21);
  stepTimesUs.sort((a, b) => a - b);

  return {
    first_contact_step: firstContact,
    min_height_m: minHeight,
    final_height_m: finalHeight,
    steps: STEPS,
    pose_sha256_rounded_7dp: signature(result),
    step_time_us_p50_single_scene: stepTimesUs[Math.floor(stepTimesUs.length / 2)],
    step_time_us_p95_single_scene: stepTimesUs[Math.ceil(stepTimesUs.length * 0.95) - 1],
  };
}

function runRapier() {
  const world = new RAPIER.World({ x: 0, y: gravity, z: 0 });
  world.timestep = DT;
  const queue = new RAPIER.EventQueue(true);
  world.createCollider(RAPIER.ColliderDesc.cuboid(2, 0.1, 2).setTranslation(0, -0.1, 0)
    .setFriction(0.5).setRestitution(0.0));
  const ball = world.createRigidBody(RAPIER.RigidBodyDesc.dynamic().setTranslation(0, height, 0)
    .setLinearDamping(0.0).setAngularDamping(0.0));
  world.createCollider(RAPIER.ColliderDesc.ball(radius).setFriction(0.5).setRestitution(0.0)
    .setActiveEvents(RAPIER.ActiveEvents.COLLISION_EVENTS), ball);
  let touching = false;
  try {
    const result = runDynamics({
      step: () => world.step(queue),
      y: () => ball.translation().y,
      contact: () => {
        queue.drainCollisionEvents((_, __, started) => { touching = started; });
        return touching;
      },
    });
    result.snapshotBytes = world.takeSnapshot().byteLength;
    return result;
  } finally {
    queue.free();
    world.free();
  }
}

function runJolt(J) {
  const fixed = 0;
  const moving = 1;
  const pairFilter = new J.ObjectLayerPairFilterTable(2);
  pairFilter.EnableCollision(fixed, moving);
  pairFilter.EnableCollision(moving, moving);
  const broadFixed = new J.BroadPhaseLayer(0);
  const broadMoving = new J.BroadPhaseLayer(1);
  const layers = new J.BroadPhaseLayerInterfaceTable(2, 2);
  layers.MapObjectToBroadPhaseLayer(fixed, broadFixed);
  layers.MapObjectToBroadPhaseLayer(moving, broadMoving);

  const settings = new J.JoltSettings();
  settings.mMaxBodies = 64;
  settings.mMaxBodyPairs = 64;
  settings.mMaxContactConstraints = 64;
  settings.mMaxWorkerThreads = 0;
  settings.mObjectLayerPairFilter = pairFilter;
  settings.mBroadPhaseLayerInterface = layers;
  settings.mObjectVsBroadPhaseLayerFilter = new J.ObjectVsBroadPhaseLayerFilterTable(layers, 2, pairFilter, 2);
  const arena = new J.JoltInterface(settings);
  J.destroy(settings);
  J.destroy(broadFixed);
  J.destroy(broadMoving);

  const system = arena.GetPhysicsSystem();
  const bodyInterface = system.GetBodyInterface();
  const g = new J.Vec3(0, gravity, 0);
  system.SetGravity(g);
  J.destroy(g);

  function body(shape, y, motionType, layer) {
    const position = new J.RVec3(0, y, 0);
    const rotation = new J.Quat(0, 0, 0, 1);
    const config = new J.BodyCreationSettings(shape, position, rotation, motionType, layer);
    config.mFriction = 0.5;
    config.mRestitution = 0.0;
    config.mLinearDamping = 0.0;
    config.mAngularDamping = 0.0;
    const result = bodyInterface.CreateBody(config);
    bodyInterface.AddBody(result.GetID(), layer === fixed
      ? J.EActivation_DontActivate : J.EActivation_Activate);
    J.destroy(config);
    J.destroy(position);
    J.destroy(rotation);
    return result;
  }

  const extents = new J.Vec3(2, 0.1, 2);
  const floor = body(new J.BoxShape(extents, 0.015), -0.1, J.EMotionType_Static, fixed);
  J.destroy(extents);
  const ball = body(new J.SphereShape(radius), height, J.EMotionType_Dynamic, moving);
  try {
    return runDynamics({
      step: () => arena.Step(DT, 1),
      y: () => {
        const pos = ball.GetPosition();
        const y = pos.GetY();
        J.destroy(pos);
        return y;
      },
      contact: () => system.WereBodiesInContact(floor.GetID(), ball.GetID()),
    });
  } finally {
    for (const item of [ball, floor]) {
      const id = item.GetID();
      bodyInterface.RemoveBody(id);
      bodyInterface.DestroyBody(id);
    }
    J.destroy(arena);
  }
}

const destination = process.argv[2];
if (!destination) throw Error("usage: node probe.mjs OUTPUT_DIRECTORY");
await RAPIER.init();
const jolt = await initJolt();
const suites = [
  ["rapier_npm_0.21.0_deterministic_wasm", runRapier],
  ["jolt_npm_1.1.2_wasm_compat", () => runJolt(jolt)],
];

const results = Object.fromEntries(suites.map(([engine, test]) => {
  // A separate warmup is excluded from timing.
  test();
  const metrics = test();
  const repeat = test();
  assert.equal(metrics.pose_sha256_rounded_7dp, repeat.pose_sha256_rounded_7dp);
  assert.equal(metrics.first_contact_step, repeat.first_contact_step);
  return [engine, { ...metrics, same_host_repeat_matches_to_7dp: true }];
}));

mkdirSync(destination, { recursive: true });
const output = { fixture: { fixed_dt_seconds: DT, sphere_radius_m: radius, initial_center_m: height,
  collision_surface_y_m: 0, gravity_m_s2: gravity }, node: process.version, platform: platform(),
  arch: arch(), scope: "single sphere + fixed box, 2s, WASM CPU on one host",
  results };
const json = JSON.stringify(output, null, 2) + "\n";
writeFileSync(join(destination, "rigid-results.json"), json);
console.log(json);

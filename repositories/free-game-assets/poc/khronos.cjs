const fs = require("node:fs");
const path = require("node:path");

const [packageDir, glb] = process.argv.slice(2);
if (!packageDir || !glb) {
  throw new Error("Uso: node khronos.cjs <pacote gltf-validator> <arquivo glb>");
}

const root = path.resolve(packageDir);
const validator = require(root);
const metadata = require(path.join(root, "package.json"));
if (metadata.name !== "gltf-validator" || metadata.version !== "2.0.0-dev.3.10") {
  throw new Error("Use o pacote Khronos gltf-validator 2.0.0-dev.3.10 do recibo");
}

async function main() {
  const bytes = fs.readFileSync(glb);
  const result = await validator.validateBytes(new Uint8Array(bytes), {
    uri: path.basename(glb),
    maxIssues: 0,
  });
  const { messages, ...summary } = result.issues;
  const codes = {};
  for (const message of messages) {
    codes[message.code] = (codes[message.code] || 0) + 1;
  }
  console.log(JSON.stringify({ version: metadata.version, ...summary, codes }, null, 2));
  if (summary.numErrors) {
    process.exitCode = 1;
  }
}

main().catch((error) => {
  process.stderr.write(String(error));
  process.exitCode = 1;
});

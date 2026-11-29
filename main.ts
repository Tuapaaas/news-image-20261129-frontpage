// The World in One Day — 29 November 2026.
// Entrypoint: copies the front-page image shipped beside this file
// into the grader's output directory. No network, no secrets, no
// dynamic code; the same input always produces the same bytes.

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1048576; // gate: at most 1 MiB
const MAX_SIDE = 1024; // gate: at most 1024 by 1024 pixels

// Read the width and height straight out of a PNG's IHDR chunk.
function pngSize(path: string): [number, number] {
  const head = readFileSync(path, { flag: "r" }).subarray(0, 33);
  return [head.readUInt32BE(16), head.readUInt32BE(20)];
}

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const target = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

const size = statSync(target).size;
if (size > MAX_BYTES) {
  console.error(
    `note: entry.png is ${size} bytes, past the ${MAX_BYTES}-byte gate limit`,
  );
}
const [width, height] = pngSize(target);
if (width > MAX_SIDE || height > MAX_SIDE) {
  console.error(
    `note: entry.png is ${width}x${height}, past the ${MAX_SIDE}x${MAX_SIDE} gate limit`,
  );
}
console.error(`wrote ${target} (${size} bytes)`);

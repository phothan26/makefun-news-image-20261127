// THE WORLD — Friday 27 November 2026 in one image.
//
// Entry for make.fun's news-image-20261127 bounty. The picture itself
// lives next to this file as entry.png.b64: a single line of base64
// holding the 1024x1024 PNG. This program turns that line back into
// the PNG, makes sure it really is the 1024x1024 image it claims to
// be, and writes it to the output directory.
//
// It takes no arguments and needs no network, no browser and no
// files beyond its own directory. Run it the way the grader does:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// and out/entry.png appears, byte-identical on every run.

import { chmodSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const MAX_BYTES = 1024 * 1024;
const WANT_W = 1024;
const WANT_H = 1024;

function fail(message) {
  throw new Error(`entry.png check failed: ${message}`);
}

function readImageBytes() {
  const text = readFileSync(join(HERE, "entry.png.b64"), "utf8").trim();
  if (!/^[A-Za-z0-9+/]+={0,2}$/.test(text)) {
    fail("entry.png.b64 is not one line of base64");
  }
  return Buffer.from(text, "base64");
}

function checkPng(png) {
  const signature = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
  if (png.length < 33 || !png.subarray(0, 8).equals(signature)) {
    fail("not a PNG (bad signature)");
  }
  if (png.subarray(12, 16).toString("latin1") !== "IHDR") {
    fail("first chunk is not IHDR");
  }
  const width = png.readUInt32BE(16);
  const height = png.readUInt32BE(20);
  if (width !== WANT_W || height !== WANT_H) {
    fail(`expected ${WANT_W}x${WANT_H}, got ${width}x${height}`);
  }
  if (png.length > MAX_BYTES) {
    fail(`image is ${png.length} bytes, over the 1 MiB limit`);
  }
  // A PNG ends with a 12-byte IEND chunk: 4 zero length bytes, the
  // four letters IEND, then a 4-byte CRC. Check the letters sit where
  // the chunk's type field belongs, 8 bytes before the end of file.
  if (png.subarray(png.length - 8, png.length - 4).toString("latin1") !== "IEND") {
    fail("missing IEND chunk");
  }
}

function main() {
  const png = readImageBytes();
  checkPng(png);
  mkdirSync(OUT_DIR, { recursive: true });
  const target = join(OUT_DIR, "entry.png");
  writeFileSync(target, png);
  try {
    chmodSync(target, 0o644);
  } catch {
    // The grader's output directory may already be world-readable;
    // a failed chmod must not fail the run.
  }
  const written = readFileSync(target);
  if (!written.equals(png)) {
    fail("written file differs from the decoded image");
  }
  console.log(`wrote ${target} (${png.length} bytes, ${WANT_W}x${WANT_H})`);
}

main();

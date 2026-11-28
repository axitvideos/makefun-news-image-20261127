// News-image entry (Node 22, standard library only).
//
// The entry is the image in entry.png beside this file. Running this
// program copies it to the output directory as entry.png: /output inside
// the grader, or $MAKEFUN_OUTPUT_DIR when that is set (outside the
// grader). No network, no randomness: the same input always produces
// the same output bytes.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, fstatSync, openSync, readSync, closeSync } from 'node:fs';
import { join } from 'node:path';

const source = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const dest = join(outDir, 'entry.png');

copyFileSync(source, dest);

// Sanity-check the image we just copied against the gate's limits and
// say so on stderr when it is past any of them.
const fd = openSync(source, 'r');
try {
  const size = fstatSync(fd).size;
  const head = Buffer.alloc(Math.min(size, 33));
  readSync(fd, head, 0, head.length, 0);
  const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  const isPng = pngSig.every((v, i) => head[i] === v) && head.toString('ascii', 12, 16) === 'IHDR';
  if (!isPng) {
    console.error('main.ts: entry.png is not a PNG');
  } else {
    const width = head.readUInt32BE(16);
    const height = head.readUInt32BE(20);
    if (size > 1048576) console.error(`main.ts: entry.png is ${size} bytes (max 1048576)`);
    if (width > 1024 || height > 1024) {
      console.error(`main.ts: entry.png is ${width}x${height} pixels (max 1024x1024)`);
    }
  }
} finally {
  closeSync(fd);
}

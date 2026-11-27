// News-image entry: copy the day's front-page image into the grader's output
// directory, creating it first and refusing to hand in an empty file.

import { copyFileSync, existsSync, mkdirSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
if (!existsSync(outDir)) mkdirSync(outDir, { recursive: true });

const source = new URL('./entry.png', import.meta.url);
const target = join(outDir, 'entry.png');
copyFileSync(source, target);

const bytes = statSync(target).size;
if (bytes === 0) throw new Error('entry.png copied but is empty');
console.log(`Wrote ${target} (${bytes} bytes)`);

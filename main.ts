// Entry: copy the finished front page (rendered with PIL + real fonts,
// committed to this repo as entry-v3.png) to the output directory.
import { copyFileSync, mkdirSync, existsSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
const src = join(process.cwd(), 'entry-v3.png');
if (!existsSync(src)) throw new Error('entry-v3.png missing from repository');
copyFileSync(src, join(outDir, 'entry.png'));
console.log('entry.png written (copied from entry-v3.png)');

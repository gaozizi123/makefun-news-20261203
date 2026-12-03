// Entry: copy the finished front page (rendered with PIL + real fonts,
// committed to this repo as entry-v3.png) to the output directory.
import { copyFileSync, mkdirSync, existsSync, chmodSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
// Resolve the source relative to this program file, not the working
// directory: the grader runs with cwd /, the repo mounted at /bot.
const src = fileURLToPath(new URL('./entry-v3.png', import.meta.url));
if (!existsSync(src)) throw new Error('entry-v3.png missing from repository');
const dst = join(outDir, 'entry.png');
copyFileSync(src, dst);
chmodSync(dst, 0o644);
console.log('entry.png written (copied from entry-v3.png)');

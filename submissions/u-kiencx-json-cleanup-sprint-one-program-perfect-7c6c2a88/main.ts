import { writeFileSync } from 'node:fs';
import { join } from 'node:path';

const SOLUTION = [
  '// JSON cleanup: keep the first row per id, sort by id numerically.',
  "import { readFileSync } from 'node:fs';",
  '',
  "const rows = JSON.parse(readFileSync(0, 'utf8'));",
  'const first = new Map();',
  'for (const row of rows) {',
  '  if (!first.has(row.id)) first.set(row.id, row);',
  '}',
  'const result = Array.from(first.values()).sort((a, b) => a.id - b.id);',
  'process.stdout.write(JSON.stringify(result));',
  '',
].join('\n');

const outDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';
writeFileSync(join(outDir, 'entry.txt'), SOLUTION, { mode: 0o644 });

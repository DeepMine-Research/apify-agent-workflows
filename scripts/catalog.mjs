import { readFileSync } from 'node:fs';

const path = new URL('../catalog/verticals.json', import.meta.url);
const { verticals } = JSON.parse(readFileSync(path, 'utf8'));
const args = process.argv.slice(2);
const usage = 'Usage: node scripts/catalog.mjs [vertical] (omit to list all verticals)';

if (args.length === 0) {
  for (const { id, name, repo_url } of verticals) {
    console.log(`${id}\t${name}\t${repo_url}`);
  }
} else if (args.length === 1 && ['-h', '--help'].includes(args[0])) {
  console.log(usage);
} else {
  const vertical = args.length === 1 && verticals.find(({ id }) => id === args[0]);
  if (vertical) {
    console.log(JSON.stringify(vertical, null, 2));
  } else {
    console.error(usage);
    console.error(`Available verticals: ${verticals.map(({ id }) => id).join(', ')}`);
    process.exitCode = 2;
  }
}

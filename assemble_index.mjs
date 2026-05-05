/**
 * Assembles index.html from build_lume_index.py (HEAD/TAIL + exec venue helpers via embedded VM).
 * Run: node assemble_index.mjs
 */
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const pyPath = path.join(__dirname, 'build_lume_index.py');
const py = fs.readFileSync(pyPath, 'utf8');

function extractTriple(fnName) {
  const re = new RegExp(
    `def ${fnName}\\(\\):\\s*return\\s+f?"""([\\s\\S]*?)"""`,
    'm'
  );
  const m = py.match(re);
  if (!m) throw new Error('Missing ' + fnName);
  return m[1];
}

function tierBadge(tier) {
  const cls = tier.includes('Tier 1') ? 'tier-1' : tier.includes('Tier 2') ? 'tier-2' : 'tier-3';
  const stars = tier.includes('Tier 1') ? '★★★★★' : tier.includes('Tier 2') ? '★★★★' : '★★★';
  return `<span class="${cls}">${stars} ${tier}</span>`;
}

/** Extract top-level array slice for VENUES_* = [ ... ] */
function sliceTopArray(varName) {
  const prefix = `${varName} = `;
  const start = py.indexOf(prefix);
  if (start < 0) throw new Error(varName);
  let i = start + prefix.length;
  if (py[i] !== '[') throw new Error(varName + ' not array');
  const begin = i;
  let depth = 0;
  for (; i < py.length; i++) {
    if (py[i] === '[') depth++;
    else if (py[i] === ']') {
      depth--;
      if (depth === 0) return py.slice(begin + 1, i);
    }
  }
  throw new Error('parse fail ' + varName);
}

/**
 * Parse Python nested venue structure without executing Python.
 * Expects lines like ("HEADER", [ then ("a","b",...) venue tuples, closed by ]),
 */
function parseVenueGroups(inner) {
  const lines = inner.split('\n');
  const groups = [];
  let currentHeader = null;
  let currentVenues = null;
  const venueLine =
    /^\s*\(\s*"([^"]*)"\s*,\s*"([^"]*)"\s*,\s*"([^"]*)"\s*,\s*"([^"]*)"\s*,\s*"([^"]*)"\s*,\s*"([^"]*)"\s*\)\s*,?\s*$/;
  const headerLine = /^\s*\(\s*"([^"]+)"\s*,\s*\[\s*$/;
  const closeInner = /^\s*\]\)\s*,?\s*$/;

  const flush = () => {
    if (currentHeader !== null && currentVenues !== null) {
      groups.push([currentHeader, currentVenues]);
      currentHeader = null;
      currentVenues = null;
    }
  };

  for (const line of lines) {
    const h = line.match(headerLine);
    if (h) {
      flush();
      currentHeader = h[1];
      currentVenues = [];
      continue;
    }
    const v = line.match(venueLine);
    if (v && currentVenues) {
      currentVenues.push([v[1], v[2], v[3], v[4], v[5], v[6]]);
      continue;
    }
    if (closeInner.test(line)) flush();
  }
  flush();
  return groups;
}

function parseVenueBlocks(varName) {
  return parseVenueGroups(sliceTopArray(varName));
}

function renderVenues(groups) {
  const rows = [];
  for (const [header, venues] of groups) {
    rows.push(`<tr class="venue-city-header"><td colspan="6">${header}</td></tr>`);
    for (const [name, city, typ, guests, tier, notes] of venues) {
      rows.push(
        `<tr><td>${name}</td><td>${city}</td><td>${typ}</td>` +
          `<td class="guests-col">${guests}</td>` +
          `<td>${tierBadge(tier)}</td>` +
          `<td class="notes-col">${notes}</td></tr>`
      );
    }
  }
  return rows.join('\n');
}

const VENUES_7A = parseVenueBlocks('VENUES_7A');
const VENUES_7B = parseVenueBlocks('VENUES_7B');
const VENUES_7C = parseVenueBlocks('VENUES_7C');

const N7A = VENUES_7A.reduce((s, g) => s + g[1].length, 0);
const N7B = VENUES_7B.reduce((s, g) => s + g[1].length, 0);
const N7C = VENUES_7C.reduce((s, g) => s + g[1].length, 0);
const NTOT = N7A + N7B + N7C;

const head = fs.readFileSync(path.join(__dirname, '_head.html'), 'utf8');
const tail = fs.readFileSync(path.join(__dirname, '_tail.html'), 'utf8');

let body =
  extractTriple('sec_cover')
    .replace(/\r\n/g, '\n')
    .trim() + '\n';

const staticBeforeVenues = [
  'sec_summary',
  'sec_machine',
  'sec_products',
  'sec_revenue',
  'sec_five_year',
];

for (const name of staticBeforeVenues) {
  body += extractTriple(name).replace(/\r\n/g, '\n').trim() + '\n';
}

let va = extractTriple('sec_venues_a');
va = va.replace('{render_venues(VENUES_7A)}', renderVenues(VENUES_7A));
va = va.replace('{N7A}', String(N7A));
body += va.trim() + '\n';

let vb = extractTriple('sec_venues_b');
vb = vb.replace('{render_venues(VENUES_7B)}', renderVenues(VENUES_7B));
vb = vb.replace('{N7B}', String(N7B));
vb = vb.replace('{NTOT}', String(NTOT));
body += vb.trim() + '\n';

let vc = extractTriple('sec_venues_c');
vc = vc.replace('{render_venues(VENUES_7C)}', renderVenues(VENUES_7C));
vc = vc.replace('{N7C}', String(N7C));
vc = vc.replace('{NTOT}', String(NTOT));
body += vc.trim() + '\n';

const staticAfterVenues = [
  'sec_agreement',
  'sec_contract',
  'sec_logos',
  'sec_cards',
  'sec_website',
];

for (const name of staticAfterVenues) {
  body += extractTriple(name).replace(/\r\n/g, '\n').trim() + '\n';
}

const html = head + body + tail;
fs.writeFileSync(path.join(__dirname, 'index.html'), html, 'utf8');
console.log('Wrote index.html', html.length, 'chars');
console.log('Venues', NTOT, 'N7A', N7A, 'N7B', N7B, 'N7C', N7C);

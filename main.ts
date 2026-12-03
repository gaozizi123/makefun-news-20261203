// The world on Thursday 3 December 2026, drawn in code: a dense
// two-column tabloid front page with 22 stories grouped by region.
// Node 22, standard library only. Writes a 1024x1024 PNG to
// $MAKEFUN_OUTPUT_DIR/entry.png (or /output/entry.png in the grader).
// Run locally: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { deflateSync } from 'node:zlib';

const W = 1024;
const H = 1024;
const pixels = new Uint8Array(W * H * 3);

type Colour = [number, number, number];
const NAVY: Colour = [18, 40, 75];
const CREAM: Colour = [255, 248, 236];
const WHITE: Colour = [255, 255, 255];
const YELLOW: Colour = [255, 201, 31];
const DARK: Colour = [25, 32, 45];
const MIDGREY: Colour = [90, 98, 110];
const RULE: Colour = [210, 204, 190];

function setPixel(x: number, y: number, c: Colour): void {
  if (x < 0 || x >= W || y < 0 || y >= H) return;
  const i = (y * W + x) * 3;
  pixels[i] = c[0];
  pixels[i + 1] = c[1];
  pixels[i + 2] = c[2];
}

function fillRect(x: number, y: number, w: number, h: number, c: Colour): void {
  for (let yy = y; yy < y + h; yy++) {
    for (let xx = x; xx < x + w; xx++) setPixel(xx, yy, c);
  }
}

function strokeRect(x: number, y: number, w: number, h: number, t: number, c: Colour): void {
  fillRect(x, y, w, t, c);
  fillRect(x, y + h - t, w, t, c);
  fillRect(x, y, t, h, c);
  fillRect(x + w - t, y, t, h, c);
}

// 5x7 bitmap font, one string per row, '1' means ink.
const FONT: Record<string, string[]> = {
  A: ['01110', '10001', '10001', '11111', '10001', '10001', '10001'],
  B: ['11110', '10001', '10001', '11110', '10001', '10001', '11110'],
  C: ['01110', '10001', '10000', '10000', '10000', '10001', '01110'],
  D: ['11100', '10010', '10001', '10001', '10001', '10010', '11100'],
  E: ['11111', '10000', '10000', '11110', '10000', '10000', '11111'],
  F: ['11111', '10000', '10000', '11110', '10000', '10000', '10000'],
  G: ['01110', '10001', '10000', '10111', '10001', '10001', '01111'],
  H: ['10001', '10001', '10001', '11111', '10001', '10001', '10001'],
  I: ['01110', '00100', '00100', '00100', '00100', '00100', '01110'],
  J: ['00111', '00010', '00010', '00010', '00010', '10010', '01100'],
  K: ['10001', '10010', '10100', '11000', '10100', '10010', '10001'],
  L: ['10000', '10000', '10000', '10000', '10000', '10000', '11111'],
  M: ['10001', '11011', '10101', '10101', '10001', '10001', '10001'],
  N: ['10001', '11001', '10101', '10011', '10001', '10001', '10001'],
  O: ['01110', '10001', '10001', '10001', '10001', '10001', '01110'],
  P: ['11110', '10001', '10001', '11110', '10000', '10000', '10000'],
  Q: ['01110', '10001', '10001', '10001', '10101', '10010', '01101'],
  R: ['11110', '10001', '10001', '11110', '10100', '10010', '10001'],
  S: ['01111', '10000', '10000', '01110', '00001', '00001', '11110'],
  T: ['11111', '00100', '00100', '00100', '00100', '00100', '00100'],
  U: ['10001', '10001', '10001', '10001', '10001', '10001', '01110'],
  V: ['10001', '10001', '10001', '10001', '10001', '01010', '00100'],
  W: ['10001', '10001', '10001', '10101', '10101', '10101', '01010'],
  X: ['10001', '01010', '00100', '00100', '00100', '01010', '10001'],
  Y: ['10001', '01010', '00100', '00100', '00100', '00100', '00100'],
  Z: ['11111', '00001', '00010', '00100', '01000', '10000', '11111'],
  '0': ['01110', '10001', '10011', '10101', '11001', '10001', '01110'],
  '1': ['00100', '01100', '00100', '00100', '00100', '00100', '01110'],
  '2': ['01110', '10001', '00001', '00110', '01000', '10000', '11111'],
  '3': ['11111', '00010', '00100', '00010', '00001', '10001', '01110'],
  '4': ['00010', '00110', '01010', '10010', '11111', '00010', '00010'],
  '5': ['11111', '10000', '11110', '00001', '00001', '10001', '01110'],
  '6': ['00110', '01000', '10000', '11110', '10001', '10001', '01110'],
  '7': ['11111', '00001', '00010', '00100', '01000', '01000', '01000'],
  '8': ['01110', '10001', '10001', '01110', '10001', '10001', '01110'],
  '9': ['01110', '10001', '10001', '01111', '00001', '00010', '01100'],
  ' ': ['00000', '00000', '00000', '00000', '00000', '00000', '00000'],
  ',': ['00000', '00000', '00000', '00000', '00100', '00100', '01000'],
  '.': ['00000', '00000', '00000', '00000', '00000', '00110', '00110'],
  '~': ['00000', '00000', '01001', '10110', '00000', '00000', '00000'],
  '-': ['00000', '00000', '00000', '01110', '00000', '00000', '00000'],
  ':': ['00000', '00100', '00100', '00000', '00100', '00100', '00000'],
  "'": ['00100', '00100', '01000', '00000', '00000', '00000', '00000'],
  '+': ['00000', '00100', '00100', '01110', '00100', '00100', '00000'],
  '%': ['11001', '11010', '00010', '00100', '01000', '01011', '10011'],
};

function textWidth(text: string, scale: number): number {
  return text.length * 6 * scale - scale;
}

function drawTextLeft(text: string, x: number, y: number, scale: number, c: Colour, bold = false): void {
  let cx = x;
  for (const ch of text.toUpperCase()) {
    const glyph = FONT[ch] ?? FONT[' ']!;
    for (let row = 0; row < 7; row++) {
      for (let col = 0; col < 5; col++) {
        if (glyph[row]![col] === '1') {
          fillRect(cx + col * scale, y + row * scale, scale, scale, c);
          if (bold) fillRect(cx + col * scale + 1, y + row * scale, scale, scale, c);
        }
      }
    }
    cx += 6 * scale;
  }
}

function drawTextCenter(text: string, cx: number, y: number, scale: number, c: Colour): void {
  drawTextLeft(text, Math.round(cx - textWidth(text, scale) / 2), y, scale, c);
}

function wrap(text: string, maxChars: number): string[] {
  const words = text.toUpperCase().split(' ');
  const lines: string[] = [];
  let line = '';
  for (const w of words) {
    if (line === '') line = w;
    else if (line.length + 1 + w.length <= maxChars) line += ' ' + w;
    else {
      lines.push(line);
      line = w;
    }
  }
  if (line !== '') lines.push(line);
  return lines;
}

// ---- the day's news: Thursday 3 December 2026 ----
// 38 stories picked from fixed sources (Reuters, AP, AFP, BBC,
// Bloomberg, Kyodo, Yonhap, Xinhua, PTI/Hindu, Al Jazeera,
// Africanews, EFE, ABC/AAP/RNZ); multi-outlet stories first.

type Story = [string, string];
type Region = { name: string; colour: Colour; icon: string; stories: Story[] };

const HERO: { head: string; sub: string; icon: string }[] = [
  { head: 'RUSSIA STRIKES KILL 25 IN UKRAINE', sub: 'Kyiv officials say; German embassy hit', icon: 'missile' },
  { head: 'NVIDIA LAWYER CONTRADICTS HUANG', sub: 'US lawmakers say, on China chip exports', icon: 'chip' },
  { head: 'WARREN BUFFETT DIES AT 96', sub: 'Oracle of Omaha; Berkshire succession watched', icon: 'glasses' },
  { head: 'XI AND KIM DEEPEN TIES', sub: 'Kim state visit to China; Seoul says no nuke nod', icon: 'fists' },
  { head: 'RECORD EL NINO, NOV HEAT +2.05C', sub: 'WMO: strongest since 1950, into 2027', icon: 'thermo' },
];

const REGIONS: Region[] = [
  {
    name: 'NORTH AMERICA', colour: [90, 60, 150], icon: 'star',
    stories: [
      ['SUPREME COURT SPLIT ON AR-15 BANS', 'AP: justices divided on state bans'],
      ['FORT HOOD KILLER FIGHTS EXECUTION', 'Hasan asks halt to 5 Dec execution'],
      ['SENATE PASSES EPSTEIN FILES BILL', 'Victims may sue for record release'],
      ['CALIFORNIA STORM FLOODS, 1 DEAD', 'Rain submerges cars; mudslides'],
      ['TRUMP CLEARS SYRIA FOR US AID', 'Arms sales need Congress: reports'],
    ],
  },
  {
    name: 'EUROPE', colour: [36, 84, 160], icon: 'circle',
    stories: [
      ['DENMARK-FRANCE NUCLEAR PLAN', 'Frederiksen meets Macron in Paris'],
      ['NORWAY OUSTS NOBEL PEACE CHAIR', 'Ruling party moves, BBC says'],
      ['UK PETROL FALLS RECORD 16P', 'Biggest monthly drop on record'],
      ['SERBIA OIL FIRM SEEKS US WAIVER', 'Russian-owned NIS asks extension'],
      ['RUBIO: UKRAINE WAR COULD SPREAD', 'Warns war could reach NATO land'],
    ],
  },
  {
    name: 'MIDDLE EAST', colour: [18, 128, 120], icon: 'crescent',
    stories: [
      ['HOUTHI DEBRIS HITS RIYADH, 4 HURT', 'Missile shrapnel; officials say'],
      ['EISENKOT NEARS ISRAELI GOVERNMENT', 'Bloc without Netanyahu: reports'],
      ['OIL ABOVE $95 ON HORMUZ CLASHES', 'Brent holds after 5% two-day gain'],
      ['UN: ISRAEL MAY HAVE COMMITTED CRIMES', 'UN says, over Lebanon; contested'],
    ],
  },
  {
    name: 'EAST ASIA', colour: [190, 50, 45], icon: 'sun',
    stories: [
      ['SEOUL: NO CHINA NOD TO NUKE NORTH', 'Seoul says after Xi-Kim summit'],
      ['S. KOREA UPHOLDS FIRST LADY JAIL', '5 years for Kim Keon Hee, gift case'],
      ['CHINA FORMS CHEMICALS GIANT', 'New SOE, advanced materials: Xinhua'],
      ['TOKYO REJECTS CHINA PROVOCATION CLAIM', 'Both sides say, East China Sea'],
      ['YEN NEAR 160 AS US-JAPAN TALKS LOOM', 'Highest since Mar 2025'],
    ],
  },
  {
    name: 'SOUTH ASIA', colour: [200, 110, 20], icon: 'triangle',
    stories: [
      ['INDIA PASSES DELIMITATION BILL', '33% women quota; map frozen to 2051'],
      ['INDIA GDP GROWS 7.9% IN Q2', 'Industry strong, farming weak'],
      ['NEPAL FLOOD TOLL RISES TO 5,366', 'August floods; glacier collapse'],
      ['INDIA REACTOR FIRST CRITICALITY', '700 MW Rawatbhata milestone'],
    ],
  },
  {
    name: 'AFRICA', colour: [176, 116, 18], icon: 'diamond',
    stories: [
      ['UN: FAMINE FLASHING RED IN HORN', 'Somalia, Sudans; $2.8bn gap: UN'],
      ['HAKIMI AFRICAN PLAYER OF YEAR', 'Morocco star wins CAF award again'],
      ['NIGERIA PASSES 66TN NAIRA BUDGET', 'Revised 2026 budget approved'],
      ['MIGRANT BOAT CAPSIZES OFF MAURITANIA', 'Hundreds feared dead, IOM says'],
    ],
  },
  {
    name: 'SOUTH AMERICA', colour: [40, 140, 70], icon: 'wave',
    stories: [
      ['LULA PRESSES MERCOSUR UNITY', 'Bloc must negotiate jointly: Lula'],
      ['BRAZIL ECONOMY SHRINKS 0.4% IN Q3', 'First shrink since 2021: IBGE'],
      ['EL NINO FLOODS SWAMP PERU, ECUADOR', 'Emergency in hundreds of districts'],
    ],
  },
  {
    name: 'OCEANIA', colour: [20, 140, 160], icon: 'dots',
    stories: [
      ['NZ ELECTION DEADLOCKED 65-65', '130 seats; recounts sought'],
      ['QUEENSLAND QUAKE 5.3 OFF MACKAY', 'No damage; no tsunami threat'],
      ['NZ HEDGEHOG TREKS RECORD 4KM', 'One night; scientists track HH7'],
    ],
  },
];

const ALSO_TODAY: string[] = [
  'EUROPA CLIPPER FLIES PAST EARTH',
  'CHINA LAUNCHES SPACE LAB PROTOTYPE',
  'POCHETTINO: WORST MAN UTD START IN 105 YRS',
  'GUKESH DRAWS GAME 7, TRAILS SINDAROV',
  '40 ELEPHANTS DIE IN KALAHARI DESERT',
  'KIM CALLS FOR MORE NUCLEAR LAUNCH WAYS',
];

// ---- tiny pixel icons, drawn in code ----

function drawIcon(kind: string, x: number, y: number, s: number, c: Colour): void {
  // s = pixel unit; icon box is 8s x 8s
  const P = (px: number, py: number, w = 1, h = 1, col: Colour = c) =>
    fillRect(x + px * s, y + py * s, w * s, h * s, col);
  switch (kind) {
    case 'missile': // arc + burst
      P(0, 6); P(1, 5); P(2, 4); P(3, 3); P(4, 2); P(5, 1);
      P(6, 0, 2, 2, YELLOW); P(7, 2); P(5, 0);
      P(0, 7, 8, 1);
      break;
    case 'chip': // square with pins
      P(2, 2, 4, 4); P(3, 3, 2, 2, YELLOW);
      P(2, 0, 1, 2); P(4, 0, 1, 2); P(6, 0, 1, 2);
      P(2, 6, 1, 2); P(4, 6, 1, 2); P(6, 6, 1, 2);
      P(0, 2, 2, 1); P(0, 5, 2, 1); P(6, 2, 2, 1); P(6, 5, 2, 1);
      break;
    case 'glasses': // two lenses + bridge
      P(0, 2, 3, 3); P(5, 2, 3, 3); P(3, 3, 2, 1);
      P(1, 3, 1, 1, YELLOW); P(6, 3, 1, 1, YELLOW);
      P(1, 6, 6, 1);
      break;
    case 'fists': // two fists facing
      P(0, 2, 3, 4); P(5, 2, 3, 4); P(1, 1, 1, 1); P(6, 1, 1, 1);
      P(3, 3, 2, 2, YELLOW);
      break;
    case 'thermo': // thermometer
      P(3, 0, 2, 5); P(2, 5, 4, 3); P(3, 6, 2, 1, YELLOW);
      P(3, 1, 2, 4, YELLOW);
      break;
    case 'star':
      P(3, 0, 2, 2); P(0, 2, 8, 2); P(1, 4, 2, 2); P(5, 4, 2, 2); P(2, 6, 1, 2); P(5, 6, 1, 2);
      break;
    case 'circle':
      P(2, 0, 4, 1); P(1, 1, 1, 1); P(6, 1, 1, 1); P(0, 2, 1, 4); P(7, 2, 1, 4);
      P(1, 6, 1, 1); P(6, 6, 1, 1); P(2, 7, 4, 1); P(3, 3, 2, 2, YELLOW);
      break;
    case 'crescent':
      P(2, 0, 3, 1); P(1, 1, 2, 1); P(0, 2, 2, 4); P(1, 6, 2, 1); P(2, 7, 3, 1);
      P(6, 1, 1, 1, YELLOW); P(5, 2, 3, 1, YELLOW); P(6, 3, 1, 1, YELLOW);
      break;
    case 'sun':
      P(2, 2, 4, 4); P(3, 0, 2, 1); P(3, 7, 2, 1); P(0, 3, 1, 2); P(7, 3, 1, 2);
      P(0, 0, 1, 1); P(7, 0, 1, 1); P(0, 7, 1, 1); P(7, 7, 1, 1);
      break;
    case 'triangle':
      P(3, 0, 2, 1); P(2, 2, 4, 1); P(1, 4, 6, 1); P(0, 6, 8, 2);
      break;
    case 'diamond':
      P(3, 0, 2, 1); P(2, 1, 4, 1); P(1, 2, 6, 1); P(2, 3, 4, 1); P(3, 4, 2, 1); P(3, 5, 2, 2);
      break;
    case 'wave':
      P(0, 3, 2, 1); P(2, 2, 2, 1); P(4, 3, 2, 1); P(6, 2, 2, 1);
      P(0, 5, 2, 1); P(2, 4, 2, 1); P(4, 5, 2, 1); P(6, 4, 2, 1);
      P(0, 7, 8, 1);
      break;
    case 'dots':
      P(1, 1, 2, 2); P(5, 1, 2, 2); P(3, 3, 2, 2, YELLOW); P(1, 5, 2, 2); P(5, 5, 2, 2);
      break;
    default:
      P(1, 1, 6, 6);
  }
}


// Minimal PNG decoder (8-bit RGB/RGBA, no interlace) + blit, stdlib only.
import { inflateSync } from 'node:zlib';
import { readFileSync, existsSync } from 'node:fs';

type Img = { w: number; h: number; rgb: Uint8Array };

function decodePng(buf: Buffer): Img {
  let off = 8;
  let w = 0, h = 0, colorType = 2;
  const idat: Buffer[] = [];
  while (off < buf.length) {
    const len = buf.readUInt32BE(off);
    const type = buf.toString('ascii', off + 4, off + 8);
    const data = buf.subarray(off + 8, off + 8 + len);
    if (type === 'IHDR') {
      w = data.readUInt32BE(0); h = data.readUInt32BE(4);
      colorType = data[9]!;
    } else if (type === 'IDAT') idat.push(Buffer.from(data));
    else if (type === 'IEND') break;
    off += 12 + len;
  }
  const bpp = colorType === 6 ? 4 : 3;
  const raw = inflateSync(Buffer.concat(idat));
  const stride = w * bpp;
  const out = new Uint8Array(w * h * 3);
  const prev = new Uint8Array(stride);
  for (let y = 0; y < h; y++) {
    const filter = raw[y * (stride + 1)]!;
    const row = raw.subarray(y * (stride + 1) + 1, (y + 1) * (stride + 1));
    const cur = new Uint8Array(stride);
    for (let x = 0; x < stride; x++) {
      const a = x >= bpp ? cur[x - bpp]! : 0;
      const b = prev[x]!;
      const c = x >= bpp ? prev[x - bpp]! : 0;
      let v = row[x]!;
      if (filter === 1) v = (v + a) & 0xff;
      else if (filter === 2) v = (v + b) & 0xff;
      else if (filter === 3) v = (v + ((a + b) >> 1)) & 0xff;
      else if (filter === 4) {
        const p = a + b - c;
        const pa = Math.abs(p - a), pb = Math.abs(p - b), pc = Math.abs(p - c);
        v = (v + (pa <= pb && pa <= pc ? a : pb <= pc ? b : c)) & 0xff;
      }
      cur[x] = v;
    }
    prev.set(cur);
    for (let x = 0; x < w; x++) {
      const si = x * bpp, di = (y * w + x) * 3;
      out[di] = cur[si]!; out[di + 1] = cur[si + 1]!; out[di + 2] = cur[si + 2]!;
    }
  }
  return { w, h, rgb: out };
}

function blit(img: Img, dx: number, dy: number, dw: number, dh: number): void {
  for (let y = 0; y < dh; y++) {
    const sy = Math.min(img.h - 1, Math.floor((y * img.h) / dh));
    for (let x = 0; x < dw; x++) {
      const sx = Math.min(img.w - 1, Math.floor((x * img.w) / dw));
      const si = (sy * img.w + sx) * 3;
      setPixel(dx + x, dy + y, [img.rgb[si]!, img.rgb[si + 1]!, img.rgb[si + 2]!]);
    }
  }
}

const HERO_FILES = ['hero-ukraine.png', 'hero-nvidia.png', 'hero-buffett.png', 'hero-xikim.png', 'hero-elnino.png'];
function heroImage(i: number): Img | null {
  for (const dir of ['', 'illustrations']) {
    const path = join(process.cwd(), dir, HERO_FILES[i]!);
    if (!existsSync(path)) continue;
    try { return decodePng(readFileSync(path)); } catch { return null; }
  }
  return null;
}

// ---- layout ----

fillRect(0, 0, W, H, CREAM);
fillRect(0, 0, W, 96, NAVY);
drawTextCenter('THE WORLD TODAY', 512, 8, 7, WHITE);
fillRect(180, 60, 664, 2, YELLOW);
drawTextCenter('THURSDAY 3 DECEMBER 2026 - 38 STORIES, 8 REGIONS', 512, 68, 3, YELLOW);
fillRect(0, 96, W, 3, YELLOW);

// Hero band: the day's five biggest stories.
const HERO_Y = 106;
const HERO_H = 124;
const HERO_W = Math.floor((W - 32 - 4 * 8) / 5);
HERO.forEach((h, i) => {
  const x = 16 + i * (HERO_W + 8);
  fillRect(x, HERO_Y, HERO_W, HERO_H, NAVY);
  const img = heroImage(i);
  if (img) { blit(img, x + 6, HERO_Y + 6, 60, 60); strokeRect(x + 5, HERO_Y + 5, 62, 62, 2, WHITE); }
  else drawIcon(h.icon, x + 10, HERO_Y + 8, 3, YELLOW);
  let cy = HERO_Y + 70;
  for (const line of wrap(h.head, 15)) { drawTextLeft(line, x + 8, cy, 2, WHITE, true); cy += 15; }
  cy += 2;
  for (const line of wrap(h.sub, 15).slice(0, 2)) { drawTextLeft(line, x + 8, cy, 1, YELLOW); cy += 9; }
});

const COL_X = [16, 520];
const COL_W = 488;
const PAD = 10;
const CHARS = 37;

function drawRegion(region: Region, x: number, y: number): number {
  const innerW = COL_W - PAD * 2;
  const itemH = 30;
  const blockH = 28 + region.stories.length * itemH + 6;
  fillRect(x, y, COL_W, blockH, WHITE);
  strokeRect(x, y, COL_W, blockH, 3, region.colour);
  fillRect(x, y, COL_W, 28, region.colour);
  drawIcon(region.icon, x + PAD, y + 6, 2, WHITE);
  drawTextLeft(region.name, x + PAD + 22, y + 4, 3, WHITE, true);
  const count = `${region.stories.length}`;
  drawTextLeft(count, x + COL_W - PAD - textWidth(count, 2), y + 7, 2, WHITE);
  let cy = y + 34;
  region.stories.forEach((story, i) => {
    fillRect(x + PAD, cy + 3, 8, 8, region.colour);
    drawTextLeft(story[0].slice(0, 38), x + PAD + 14, cy, 2, NAVY, true);
    drawTextLeft(story[1].slice(0, CHARS), x + PAD + 14, cy + 14, 2, MIDGREY);
    cy += itemH;
    if (i < region.stories.length - 1) fillRect(x + PAD, cy - 3, innerW, 1, RULE);
  });
  return blockH;
}

let leftY = HERO_Y + HERO_H + 10;
for (const region of REGIONS.slice(0, 4)) leftY += drawRegion(region, COL_X[0]!, leftY) + 8;

let rightY = HERO_Y + HERO_H + 10;
for (const region of REGIONS.slice(4)) rightY += drawRegion(region, COL_X[1]!, rightY) + 8;

// Also-today strip under the shorter column.
const alsoY = rightY;
const alsoH = 30 + ALSO_TODAY.length * 20 + 6;
fillRect(COL_X[1]!, alsoY, COL_W, alsoH, NAVY);
drawTextLeft('ALSO TODAY', COL_X[1]! + PAD, alsoY + 5, 3, YELLOW, true);
let ay = alsoY + 34;
for (const line of ALSO_TODAY) {
  fillRect(COL_X[1]! + PAD, ay + 3, 8, 8, YELLOW);
  drawTextLeft(line, COL_X[1]! + PAD + 14, ay, 2, WHITE);
  ay += 20;
}

// Footer.
fillRect(0, 976, W, 48, NAVY);
drawTextCenter('EVERY STORY ABOVE HAPPENED ON THURSDAY 3 DECEMBER 2026', 512, 982, 3, WHITE);
drawTextCenter('SOURCES: REUTERS, AP, AFP, BBC, BLOOMBERG, KYODO, YONHAP, XINHUA', 512, 1004, 2, YELLOW);

// ---- PNG encoding (RGB, filter 0, zlib) ----

const crcTable = new Int32Array(256);
for (let n = 0; n < 256; n++) {
  let c = n;
  for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
  crcTable[n] = c;
}

function crc32(buf: Buffer): number {
  let c = 0xffffffff;
  for (const byte of buf) c = crcTable[(c ^ byte) & 0xff]! ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
}

function chunk(type: string, data: Buffer): Buffer {
  const len = Buffer.alloc(4);
  len.writeUInt32BE(data.length, 0);
  const body = Buffer.concat([Buffer.from(type, 'ascii'), data]);
  const crc = Buffer.alloc(4);
  crc.writeUInt32BE(crc32(body), 0);
  return Buffer.concat([len, body, crc]);
}

const raw = Buffer.alloc(H * (1 + W * 3));
for (let y = 0; y < H; y++) {
  raw[y * (1 + W * 3)] = 0;
  Buffer.from(pixels.buffer, y * W * 3, W * 3).copy(raw, y * (1 + W * 3) + 1);
}

const ihdr = Buffer.alloc(13);
ihdr.writeUInt32BE(W, 0);
ihdr.writeUInt32BE(H, 4);
ihdr[8] = 8;
ihdr[9] = 2;

const png = Buffer.concat([
  Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]),
  chunk('IHDR', ihdr),
  chunk('IDAT', deflateSync(raw, { level: 9 })),
  chunk('IEND', Buffer.alloc(0)),
]);

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, 'entry.png'), png);
console.error(`entry.png written: ${png.length} bytes, ${W}x${H} pixels`);

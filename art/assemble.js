// Puts a painted level together from separate objects. Run from the project root:
//   node art/assemble.js level1      (or level2, level3, level4 or level5)
// In art/objects/<level>, room.png is the place with nothing in it. Every other picture there is one object with its own soft shadow, on a see-through ground.
// layout.json lists them from the back to the front, with the place of the top left corner in picture pixels (world x + 36, + 170 in level3, + 340 in level4 or + 230 in level5).
// To fix an object, change only its picture. To move it, change its x and y. Then run this again.
// The pictures are stored before the final light, which finish puts over the whole level, so an object never needs its own.
// Levels 3, 4 and 5 have no such step: their pictures already have the colors of the game.
const fs = require('fs'), { execFileSync } = require('child_process');
const convert = (args, input) => execFileSync('convert', args, { input, maxBuffer: 64e6 });
const size = file => { const b = fs.readFileSync(file); return [b.readUInt32BE(16), b.readUInt32BE(20)]; };

function assemble(level) {
  const dir = `art/objects/${level}`, layout = JSON.parse(fs.readFileSync(`${dir}/layout.json`, 'utf8'));
  const names = layout.map(o => o.name), files = fs.readdirSync(dir).filter(f => f.endsWith('.png') && f !== 'room.png').map(f => f.slice(0, -4));
  const twice = names.filter((n, i) => names.indexOf(n) !== i), lost = files.filter(f => !names.includes(f));
  if (twice.length || lost.length) throw Error(`layout.json: listed twice: ${twice.join(', ') || 'none'}; not listed: ${lost.join(', ') || 'none'}`);
  const [W, H] = size(`${dir}/room.png`), out = convert([`${dir}/room.png`, '-depth', '8', 'rgb:-']);
  for (const { name, x, y } of layout) {
    const file = `${dir}/${name}.png`, [w, h] = size(file), p = convert([file, '-depth', '8', 'rgba:-']);
    if (x < 0 || y < 0 || x + w > W || y + h > H) throw Error(`${name} reaches outside the picture`);
    for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
      const k = 4 * (j * w + i), a = p[k + 3] / 255, q = 3 * ((y + j) * W + x + i);
      if (a) for (let c = 0; c < 3; c++) out[q + c] = Math.round(out[q + c] * (1 - a) + p[k + c] * a);
    }
  }
  return { out, W, H };
}

// Do not rewrite an identical image just to change PNG metadata. New
// encodings exclude timestamps so repeat renders have matching hashes.
const save = (kind, file, data, type, W, H) => {
  if (fs.existsSync(file) && size(file).join(',') === [W, H].join(',') &&
      convert([file, '-depth', '8', `${kind}:-`]).equals(data)) return;
  convert(['-size', `${W}x${H}`, '-depth', '8', `${kind}:-`, '-define', 'png:exclude-chunks=date,time', `${type}:${file}`], data);
};

// Levels 3, 4 and 5: the finished picture is house.png. What goes over the cat (front.png: walls, near.png: furniture) is cut out of it, in the shapes those files have.
const house = level => ({ out, W, H }) => {
  save('rgb', `${level}/house.png`, out, 'PNG24', W, H);
  for (const file of [`${level}/front.png`, `${level}/near.png`]) {
    const over = convert([file, '-depth', '8', 'rgba:-']);
    for (let k = 0; k < W * H; k++) if (over[4 * k + 3]) out.copy(over, 4 * k, 3 * k, 3 * k + 3);
    save('rgba', file, over, 'PNG32', W, H);
  }
};

const finish = {
  level1({ out, W, H }) {
    // The gain of every pixel is kept, so the level check can look at the art without the final contrast, as it does for mood.py.
    const gain = Buffer.alloc(out.length, 100), near = Buffer.alloc(W * H * 4);
    for (let k = 0; k < out.length; k += 3) {
      const l = .299 * out[k] + .587 * out[k + 1] + .114 * out[k + 2];
      // A gentle S curve, with a soft shoulder for sunlight and white ceramics.
      const slope = 1 + .19 * (l - 132) / 132 * (1 - l / 255) * 2;
      for (let j = 0; j < 3; j++) {
        const raw = out[k + j], value = Math.max(0, Math.min(255, Math.round(raw * slope + (raw - l) * .025)));
        if (raw) gain[k + j] = Math.round(100 * value / raw);
        out[k + j] = value;
      }
    }
    // Only the rolled fronts and legs of the sofa pass in front of a seated cat.
    for (let y = 376; y <= 425; y++) for (let x = 350; x <= 481; x++) {
      const k = W * y + x;
      if ((x < 371 || x >= 457) && y <= (x < 371 ? 423 : 424)) { out.copy(near, 4 * k, 3 * k, 3 * k + 3); near[k * 4 + 3] = 255; }
    }
    save('rgb', 'level1/home.png', out, 'PNG24', W, H); save('rgba', 'level1/near.png', near, 'PNG32', W, H); save('rgb', 'check/light/level1.png', gain, 'PNG24', W, H);
  },
  level2({ out, W, H }) {
    const gain = Buffer.alloc(out.length, 100), clamp = (n, max = 255) => Math.min(max, Math.max(0, n));
    for (let y = 0; y < H; y++) for (let i = 0; i < W; i++) {
      const k = 3 * (y * W + i), x = i - 36, l = .299 * out[k] + .587 * out[k + 1] + .114 * out[k + 2];
      // Cool reflected light in the dark parts, and haze over the houses and trees behind the fence.
      const fill = Math.max(0, 1 - l / 100), far = x >= 578 && x < 1490 && y > 172 && y < 355;
      const haze = far ? .23 * clamp((y - 172) / 60, 1) * clamp((355 - y) / 23, 1) * clamp((x - 578) / 42, 1) * clamp((1490 - x) / 41, 1) : 0;
      // Shade under the tree, and the noon sun in slanting rays through the greenhouse.
      const shade = x >= 2038 && x < 2450 && y >= 497 && y < 532 ? Math.max(0, 1 - ((x - 2235) / 208) ** 2 - ((y - 509) / 18) ** 2) : 0;
      const ray = x > 1576 && x < 1955 && y < 492 && y > 175 + Math.abs(x - 1795) * .34 ? clamp(Math.cos((x + y * .056) * .069) * .9 + .15, 1) : 0;
      const contrast = 1 + .27 * (l - 132) / 132 * (1 - l / 255) * 2;
      for (let j = 0; j < 3; j++) {
        let raw = Math.round(out[k + j] + fill * [45, 56, 68][j]); if (far) raw += ([164, 184, 196][j] - raw) * haze;
        const value = clamp(Math.round(raw * (contrast * (1 - shade * [.49, .33, .18][j] + ray * [.14, .1, .04][j]))));
        out[k + j] = value; if (raw) gain[k + j] = Math.round(100 * value / raw);
      }
    }
    // The near posts of the open windows go over the cat. They are cut out of the finished picture, in the shapes they have on the sheet.
    const spr = JSON.parse(fs.readFileSync('level2/sprites.js', 'utf8').match(/const SPR = (.*);/)[1]), posts = JSON.parse(fs.readFileSync('level2/game.js', 'utf8').match(/const POSTS = (.*);/)[1].replace(/'/g, '"'));
    const [SW, SH] = size('level2/sheet.png'), sheet = convert(['level2/sheet.png', '-depth', '8', 'rgba:-']);
    for (const [name, px, py] of posts) {
      const [a, b, w, h] = spr[name];
      for (let r = 0; r < h; r++) for (let i = 0; i < w; i++) { const k = 4 * ((b + r) * SW + a + i), q = 3 * ((py + r) * W + px + 36 + i); if (sheet[k + 3]) out.copy(sheet, k, q, q + 3); }
    }
    save('rgb', 'level2/yard.png', out, 'PNG24', W, H); save('rgb', 'check/light/level2.png', gain, 'PNG24', W, H); save('rgba', 'level2/sheet.png', sheet, 'PNG32', SW, SH);
  },
  level3: house('level3'),
  level4: house('level4'),
  level5: house('level5')
};

const level = process.argv[2];
if (!finish[level]) { console.error(`Which level? ${Object.keys(finish).join(', ')}`); process.exit(1); }
finish[level](assemble(level));

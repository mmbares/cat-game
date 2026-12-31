// Puts a painted level together from separate objects. Run from the project root:
//   node art/assemble.js level1
// art/objects/level1/room.png is the empty house. Every other picture there is one object with its own soft shadow, on a see-through ground.
// layout.json lists them from the back to the front, with the place of the top left corner in picture pixels (world x + 36).
// To fix an object, change only its picture. To move it, change its x and y. Then run this again.
// The pictures are stored before the final contrast, which finish() puts over the whole level, so an object never needs its own.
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
    // Do not rewrite an identical image just to change PNG metadata. New
    // encodings exclude timestamps so repeat renders have matching hashes.
    const save = (kind, file, data, type) => {
      if (fs.existsSync(file) && size(file).join(',') === [W, H].join(',') &&
          convert([file, '-depth', '8', `${kind}:-`]).equals(data)) return;
      convert(['-size', `${W}x${H}`, '-depth', '8', `${kind}:-`, '-define', 'png:exclude-chunks=date,time', `${type}:${file}`], data);
    };
    save('rgb', 'level1/home.png', out, 'PNG24'); save('rgba', 'level1/near.png', near, 'PNG32'); save('rgb', 'check/light/level1.png', gain, 'PNG24');
  }
};

const level = process.argv[2];
if (!finish[level]) { console.error(`Which level? ${Object.keys(finish).join(', ')}`); process.exit(1); }
finish[level](assemble(level));

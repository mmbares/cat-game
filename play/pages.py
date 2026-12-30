"""Package the existing offline build as a GitHub Pages PWA (no external assets)."""
import hashlib
import json
from pathlib import Path
from PIL import Image

OUT = Path('out/pages')
OUT.mkdir(parents=True, exist_ok=True)
html = Path('out/Cat game.html').read_text()
head = '''<link rel="manifest" href="./manifest.webmanifest">
<link rel="apple-touch-icon" href="./apple-touch-icon.png">
<meta name="theme-color" content="#12363f">
<meta name="apple-mobile-web-app-capable" content="yes">
<script>
if ('serviceWorker' in navigator && window.isSecureContext) {
  navigator.serviceWorker.register('./service-worker.js').catch(e => console.warn('Offline setup failed', e));
}
</script>
'''
(OUT / 'index.html').write_text(html.replace('</head>', head + '</head>', 1))
manifest = {
    'id': './', 'name': 'Cat game', 'short_name': 'Cat game',
    'start_url': './', 'scope': './', 'display': 'standalone',
    'background_color': '#12363f', 'theme_color': '#12363f',
    'icons': [{'src': f'icon-{n}.png', 'sizes': f'{n}x{n}', 'type': 'image/png', 'purpose': 'any'} for n in (192, 512)]
}
(OUT / 'manifest.webmanifest').write_text(json.dumps(manifest, indent=2) + '\n')
# Use the original Wonton sprite, not a new art asset or a reference photo.
x, y, w, h = json.loads(Path('play/cats/where.json').read_text())['sit0']
sprite = Image.open('play/cats/wonton.png').convert('RGBA').crop((x, y, x+w, y+h))
sprite = sprite.crop(sprite.getbbox())
for n, name in [(192, 'icon-192.png'), (512, 'icon-512.png'), (180, 'apple-touch-icon.png')]:
    icon = Image.new('RGBA', (n, n), '#12363f')
    factor = (n * 0.72) / max(sprite.size)
    cat = sprite.resize(tuple(round(d * factor) for d in sprite.size), Image.Resampling.NEAREST)
    icon.alpha_composite(cat, ((n-cat.width)//2, (n-cat.height)//2))
    icon.convert('RGB').save(OUT / name)
template = Path('play/service-worker.js').read_text()
digest = hashlib.sha256(template.encode())
for name in ['index.html', 'manifest.webmanifest', 'icon-192.png', 'icon-512.png', 'apple-touch-icon.png']:
    digest.update((OUT / name).read_bytes())
(OUT / 'service-worker.js').write_text(template.replace('@VERSION@', digest.hexdigest()[:20]))
(OUT / '.nojekyll').touch()
print(f'Pages bundle: {OUT}, {digest.hexdigest()[:20]}')

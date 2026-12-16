// Convierte los wireframes HTML en SVG con texto editable (para pegar en Figma).
// Cada caja con fondo o borde se vuelve <rect>; cada línea de texto se vuelve <text>.
// Uso: node tools/html_to_svg.js   (requiere haber corrido build_wireframes.py)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..', 'wireframes');

function extract() {
  const out = [];
  const px = (v) => parseFloat(v) || 0;
  const visibleColor = (c) => c && c !== 'transparent' && !/rgba\(.*,\s*0\)$/.test(c);
  const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  const sx = window.scrollX, sy = window.scrollY;

  for (const el of document.body.querySelectorAll('*')) {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    const r = el.getBoundingClientRect();
    if (r.width < 0.5 || r.height < 0.5) continue;
    const x = r.left + sx, y = r.top + sy, w = r.width, h = r.height;
    const radius = px(cs.borderTopLeftRadius);
    const rx = radius >= Math.min(w, h) / 2 - 0.5 ? Math.min(w, h) / 2 : radius;
    const bw = ['Top', 'Right', 'Bottom', 'Left'].map((s) => px(cs['border' + s + 'Width']));
    const bc = ['Top', 'Right', 'Bottom', 'Left'].map((s) => cs['border' + s + 'Color']);
    const uniform = bw.every((v) => v === bw[0]) && bc.every((v) => v === bc[0]) && bw[0] > 0;
    const shadow = cs.boxShadow && cs.boxShadow !== 'none';
    const fill = visibleColor(cs.backgroundColor) ? cs.backgroundColor : null;
    if (fill || uniform || shadow) {
      let a = `<rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}"`;
      if (rx) a += ` rx="${rx.toFixed(1)}"`;
      a += ` fill="${fill || 'none'}"`;
      if (uniform) a += ` stroke="${bc[0]}" stroke-width="${bw[0]}"`;
      if (shadow) a += ` filter="url(#sh)"`;
      out.push(a + '/>');
    }
    if (!uniform) {
      const sides = [
        [x, y, w, bw[0], bc[0]], [x + w - bw[1], y, bw[1], h, bc[1]],
        [x, y + h - bw[2], w, bw[2], bc[2]], [x, y, bw[3], h, bc[3]],
      ];
      for (const [lx, ly, lw, lh, c] of sides) {
        if (lw > 0 && lh > 0 && visibleColor(c)) out.push(`<rect x="${lx.toFixed(1)}" y="${ly.toFixed(1)}" width="${lw.toFixed(1)}" height="${lh.toFixed(1)}" fill="${c}"/>`);
      }
    }
    // Viñetas de listas (pseudo-elemento ::before cuadrado)
    const bef = getComputedStyle(el, '::before');
    if (bef.content && bef.content !== 'none' && visibleColor(bef.backgroundColor)) {
      out.push(`<rect x="${(x + px(bef.left)).toFixed(1)}" y="${(y + px(bef.top)).toFixed(1)}" width="${px(bef.width)}" height="${px(bef.height)}" fill="${bef.backgroundColor}"/>`);
    }
  }

  // Texto: una etiqueta <text> por línea visual
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let node;
  while ((node = walker.nextNode())) {
    const raw = node.textContent;
    if (!raw.trim()) continue;
    const pe = node.parentElement;
    const cs = getComputedStyle(pe);
    if (cs.display === 'none' || cs.visibility === 'hidden' || pe.closest('style,title,head')) continue;
    const words = [];
    const re = /\S+/g; let m;
    while ((m = re.exec(raw))) {
      const range = document.createRange();
      range.setStart(node, m.index); range.setEnd(node, m.index + m[0].length);
      const rects = [...range.getClientRects()].filter((q) => q.width > 0);
      if (!rects.length) continue;
      words.push({ t: m[0], r: rects[0], last: rects[rects.length - 1] });
    }
    const lines = [];
    for (const wd of words) {
      const l = lines.find((ln) => Math.abs(ln.top - wd.r.top) < 2);
      if (l) { l.words.push(wd); l.right = wd.last.right; } else lines.push({ top: wd.r.top, h: wd.r.height, left: wd.r.left, right: wd.last.right, words: [wd] });
    }
    const fs_ = px(cs.fontSize);
    const ls = cs.letterSpacing === 'normal' ? 0 : px(cs.letterSpacing);
    const tt = cs.textTransform;
    const weight = cs.fontWeight;
    const underline = (cs.textDecorationLine || cs.textDecoration || '').includes('underline');
    for (const ln of lines) {
      let s = ln.words.map((w) => w.t).join(' ');
      if (tt === 'uppercase') s = s.toUpperCase();
      const base = ln.top + sy + ln.h * 0.8;
      out.push(`<text x="${(ln.left + sx).toFixed(1)}" y="${base.toFixed(1)}" font-family="Inter" font-size="${fs_}" font-weight="${weight}" fill="${cs.color}"${ls ? ` letter-spacing="${ls.toFixed(2)}"` : ''} xml:space="preserve">${esc(s)}</text>`);
      if (underline) out.push(`<rect x="${(ln.left + sx).toFixed(1)}" y="${(base + 2).toFixed(1)}" width="${(ln.right - ln.left).toFixed(1)}" height="1" fill="${cs.color}"/>`);
    }
  }
  const W = Math.ceil(document.documentElement.scrollWidth), H = Math.ceil(document.documentElement.scrollHeight);
  return { W, H, body: out.join('\n') };
}

(async () => {
  const browser = await chromium.launch();
  const jobs = [['portada.html', 'svg/00-portada.svg', 2048]];
  for (const dir of ['anotado', 'completo', 'limpio', 'v3']) {
    for (const f of fs.readdirSync(path.join(ROOT, dir)).filter((f) => f.endsWith('.html')).sort()) {
      jobs.push([`${dir}/${f}`, `svg/${dir}/${f.replace('.html', '.svg')}`, dir === 'anotado' ? 2048 : (dir === 'limpio' || dir === 'v3') ? 1920 : 1600]);
    }
  }
  for (const [src, dst, width] of jobs) {
    const page = await browser.newPage({ viewport: { width, height: 1000 } });
    await page.goto('file://' + path.join(ROOT, src));
    await page.evaluate(() => document.fonts.ready);
    const { W, H, body } = await page.evaluate(extract);
    const svg = `<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">\n<defs><filter id="sh" x="-5%" y="-5%" width="110%" height="110%"><feDropShadow dx="0" dy="8" stdDeviation="16" flood-opacity="0.12"/></filter></defs>\n<rect width="${W}" height="${H}" fill="${(src.startsWith('limpio') || src.startsWith('v3')) ? '#ffffff' : '#f2f2f2'}"/>\n${body}\n</svg>\n`;
    fs.mkdirSync(path.dirname(path.join(ROOT, dst)), { recursive: true });
    fs.writeFileSync(path.join(ROOT, dst), svg);
    console.log(dst, `${W}x${H}`, (svg.length / 1024).toFixed(0) + ' KB');
    await page.close();
  }
  await browser.close();
})();

// Logo de canto, cartão final (3 s, 24 qps) e capas, no padrão dos reels da MYB
const { chromium } = require('playwright'), fs = require('fs');
const font = fs.readFileSync(__dirname + '/Montserrat.ttf').toString('base64');
const tile = (l, c, s, st = '') => `<b style="background:${c};width:${s}px;height:${s}px;border-radius:${s * .2}px;font-size:${s * .6}px;${st}">${l}</b>`;
const logo = (s, f = () => '') => `<div class="logo" style="gap:${s * .13}px">${tile('M', '#2f6bff', s, f(0))}${tile('Y', '#1fa5ae', s, f(1))}${tile('B', '#6a5bdc', s, f(2))}</div>`;
const css = `@font-face{font-family:M;src:url(data:font/ttf;base64,${font});font-weight:100 900}*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;font-family:M;color:#fff;overflow:hidden}.logo{display:flex}.logo b{display:flex;align-items:center;justify-content:center;font-weight:900;color:#fff}`;
const e = (t, a, d = .4) => { const u = Math.min(1, Math.max(0, (t - a) / d)); return 1 - (1 - u) ** 3; };
const up = (t, a) => `opacity:${e(t, a)};transform:translateY(${40 * (1 - e(t, a))}px)`;
const card = t => `<div style="position:absolute;inset:0;background:#0b1d38;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding-bottom:120px">
 ${logo(164, i => `transform:scale(${e(t, .1 + i * .1)})`)}
 <div style="font:600 46px M;color:#c9d5e6;margin-top:50px;${up(t, .45)}">Soluções para sua obra</div>
 <div style="font:900 94px/1.12 M;margin-top:100px;${up(t, .6)}">Quer assim<br><span style="color:#ffb81c">na sua obra?</span></div>
 <div style="font:900 66px M;background:#22c55e;border-radius:80px;padding:34px 110px;margin-top:70px;${up(t, .8)}">(11) 98820-0543</div>
 <div style="font:600 42px M;color:#c9d5e6;margin-top:48px;${up(t, .95)}">Manda o projeto no WhatsApp</div>
 <div style="font:800 44px M;color:#ffb81c;margin-top:40px;${up(t, 1.05)}">@myb.hidraulica</div></div>`;
const cover = (img, tag, a, b) => `<div style="position:absolute;inset:0;background:#f6f6f3"><img src="data:image/png;base64,${fs.readFileSync(img).toString('base64')}" style="position:absolute;left:-54px;top:375px;width:1188px;-webkit-mask-image:linear-gradient(transparent,#000 12%)">
 <div style="position:absolute;left:0;right:0;top:1030px;bottom:0;background:#0b1d38"></div>
 <div style="position:absolute;left:70px;top:285px;display:flex;align-items:center;gap:24px;color:#0b1d38;font:700 38px M">${logo(64)}Soluções para sua obra</div>
 <div style="position:absolute;left:70px;right:50px;top:1095px"><span style="background:#ffb81c;color:#0b1d38;font:900 36px M;padding:12px 22px">${tag}</span>
 <div style="font:900 92px/1.1 M;margin-top:34px">${a}<br><span style="color:#ffb81c">${b}</span></div></div>
 <div style="position:absolute;left:70px;right:70px;top:1520px;display:flex;justify-content:space-between;font:700 34px M"><span>@myb.hidraulica</span><span style="color:#ffb81c">assista ▸</span></div></div>`;
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  const shot = async (html, path) => { await p.setContent(`<style>${css}</style>${html}`); await p.evaluate(() => document.fonts.ready); await p.screenshot({ path, omitBackground: true }); };
  fs.mkdirSync('tmp', { recursive: true });
  await shot(`<div style="position:absolute;left:70px;top:112px">${logo(68)}</div>`, 'tmp/canto.png');
  await shot(cover('tmp/ppr.png', 'PPR · TERMOFUSÃO', 'Duas peças', 'viram uma só'), 'tmp/capa_ppr.png');
  await shot(cover('tmp/pex.png', 'PEX · CRIMPAGEM', 'Como o anel', 'segura a água?'), 'tmp/capa_pex.png');
  await p.setContent(`<style>${css}</style><div id=r></div>`);
  for (let i = 0; i < 72; i++) { await p.evaluate(h => { r.innerHTML = h; }, card(i / 24)); if (!i) await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: `tmp/c_${String(i).padStart(3, '0')}.png` }); }
  await b.close();
})();

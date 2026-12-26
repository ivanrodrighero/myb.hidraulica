// export every pen stroke, magnet and narration cue -> out/events.json, subtitles -> out/subs.json
import fs from 'fs'; const { openDemo, closeServer } = await import((process.env.LIB || '/root/lemo-opuscar') + '/core/render/page.mjs');
const dir = process.argv[2], { browser, page } = await openDemo(dir);
fs.writeFileSync(dir + '/out/events.json', JSON.stringify(await page.evaluate(() => window.EV)));
fs.writeFileSync(dir + '/out/subs.json', JSON.stringify(await page.evaluate(() => window.SUBS.map(s => ({ t0: +s.t0.toFixed(2), t1: +s.t1.toFixed(2), text: s.text })))));
await browser.close(); closeServer();

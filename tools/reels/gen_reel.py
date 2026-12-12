"""Monta um Reel MYB simples (1080x1920, 30 fps) a partir de cenas: vídeo ou foto + texto animado.
Trilha: music.wav original do projeto Remotion, com whoosh nas transições. Uso: chamado por um plano (ver plano_*.py).
"""
import os, subprocess, tempfile
from playwright.sync_api import sync_playwright

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SFX = os.path.join(REPO, "midia/acervo-fabrica/reels/remotion-reel-fabrica/public")
CSS = """*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;background:transparent;font-family:Montserrat;color:#fff}
.logo{position:absolute;left:70px;top:150px;display:flex;gap:8px}.logo b{width:46px;height:46px;border-radius:9px;display:flex;align-items:center;justify-content:center;font:800 28px Montserrat}
.top{position:absolute;left:70px;right:70px;top:250px}.bot{position:absolute;left:70px;right:70px;bottom:330px}
.tag{display:inline-block;background:#ffc20e;color:#0d1f3c;font:800 34px Montserrat;padding:10px 22px;margin-bottom:22px}
h1{font:900 92px/1.05 Montserrat;text-shadow:0 6px 30px rgba(0,0,0,.6)}h1 em{font-style:normal;color:#ffc20e;display:block}
p{font:600 42px/1.3 Inter;margin-top:20px;text-shadow:0 4px 20px rgba(0,0,0,.7)}
.wa{display:inline-block;background:#25d366;color:#04230f;font:900 58px Montserrat;padding:24px 46px;border-radius:70px;margin-top:40px}
.c{text-align:center}"""
LOGO = '<div class="logo"><b style="background:#2f6bff">M</b><b style="background:#1fb5a8">Y</b><b style="background:#6a4bdc">B</b></div>'


def build(scenes, out_mp4):
    tmp = tempfile.mkdtemp()
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
        for i, s in enumerate(scenes):
            pg.set_content(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{LOGO}{s['html']}</body></html>")
            pg.wait_for_timeout(150); pg.screenshot(path=f"{tmp}/fg{i}.png", omit_background=True)
        b.close()
    parts = []
    for i, s in enumerate(scenes):
        d = s["dur"]; out = f"{tmp}/s{i}.mp4"
        src = s.get("video") or s.get("photo")
        if s.get("video"):
            inp = ["-ss", str(s.get("ss", 0)), "-t", str(d), "-i", os.path.join(REPO, src)]
        elif s.get("photo"):
            inp = ["-loop", "1", "-framerate", "30", "-t", str(d), "-i", os.path.join(REPO, src)]
        else:
            inp = ["-f", "lavfi", "-t", str(d), "-i", "color=c=0x0d1f3c:s=1080x1920:r=30"]
        z = "1+0.05*t/%s" % d
        bgf = (f"[0:v]setsar=1,fps=30,split[a][b];"
               f"[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:2,colorchannelmixer=rr=.5:gg=.5:bb=.55[blur];"
               f"[b]scale=1080:1920:force_original_aspect_ratio=decrease,"
               f"scale=w='trunc(iw*({z})/2)*2':h='trunc(ih*({z})/2)*2':eval=frame,colorchannelmixer=rr=.8:gg=.8:bb=.85[fit];"
               f"[blur][fit]overlay=x='(W-w)/2':y='(H-h)/2':eval=frame[bg]")
        if not src:
            bgf = "[0:v]format=rgb24,setsar=1[bg]"
        fc = (bgf + f";[1:v]format=rgba,fade=t=in:st=0.1:d=0.35:alpha=1[f];"
              f"[bg][f]overlay=x=0:y='max(0,30-90*(t-0.1))':eval=frame,format=yuv420p[v]")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *inp, "-loop", "1", "-framerate", "30", "-t", str(d), "-i", f"{tmp}/fg{i}.png",
                        "-filter_complex", fc, "-map", "[v]", "-t", str(d), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-r", "30", out], check=True)
        parts.append(out)
    lst = f"{tmp}/l.txt"; open(lst, "w").write("".join(f"file '{x}'\n" for x in parts))
    total = sum(s["dur"] for s in scenes)
    # trilha + whoosh em cada corte
    cuts, t = [], 0
    for s in scenes[:-1]:
        t += s["dur"]; cuts.append(t)
    sfx_in, sfx_f = [], []
    for k, c in enumerate(cuts):
        sfx_in += ["-i", os.path.join(SFX, "whoosh.wav")]
        sfx_f.append(f"[{k + 2}:a]adelay={int((c - 0.2) * 1000)}|{int((c - 0.2) * 1000)},volume=0.6[w{k}]")
    mix = "".join(f"[w{k}]" for k in range(len(cuts)))
    af = (f"[1:a]atrim=0:{total},afade=t=out:st={total - 1}:d=1,volume=0.8[m];" + ";".join(sfx_f) +
          f";[m]{mix}amix=inputs={len(cuts) + 1}:normalize=0,loudnorm=I=-14:TP=-1.5[a]")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                    "-stream_loop", "-1", "-i", os.path.join(SFX, "music.wav"), *sfx_in,
                    "-filter_complex", af, "-map", "0:v", "-map", "[a]", "-t", str(total),
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out_mp4], check=True)
    print(out_mp4)

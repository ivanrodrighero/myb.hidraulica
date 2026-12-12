"""Gera Stories MYB (1080x1920, 6,5 s, H.264 + AAC) a partir de um plano.

Uso: python3 gen.py <plano.py> <pasta_saida> [ID ...]
O plano define STORIES = [dict(id=, date="2026-12-13", time="07:30", kind=, ...)].
Tipos: photo, big, stat, versus, poll, quiz, ask, cta, teaser, question.
"""
import html, importlib.util, os, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(ROOT, "..", ".."))
AUDIO = [os.path.join(ROOT, "audio", f) for f in sorted(os.listdir(os.path.join(ROOT, "audio")))]
W, H, DUR = 1080, 1920, 6.5

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;background:transparent;overflow:hidden}
body{font-family:'Montserrat',sans-serif;color:#fff}
.bg{position:absolute;inset:0;background:radial-gradient(900px 700px at 50% -5%,#173a63 0%,rgba(23,58,99,0) 70%),
 radial-gradient(700px 700px at 50% 58%,rgba(20,140,130,.22) 0%,rgba(20,140,130,0) 70%),linear-gradient(#0d1f38,#08111f)}
.photo{position:absolute;inset:0;background-size:cover;background-position:center}
.shade{position:absolute;inset:0;background:linear-gradient(rgba(6,14,28,.25) 0%,rgba(6,14,28,.15) 35%,rgba(6,14,28,.85) 62%,rgba(6,14,28,.95) 100%)}
.logo{position:absolute;left:72px;top:160px;display:flex;gap:6px}
.logo span{width:30px;height:38px;border:3px solid #fff;display:flex;align-items:center;justify-content:center;font:800 17px Montserrat;color:#fff}
.wrap{position:absolute;left:90px;right:90px;text-align:center;display:flex;flex-direction:column;align-items:center}
.pill{background:#1fc3b3;color:#05222a;font:800 30px Montserrat;letter-spacing:3px;padding:12px 30px;border-radius:40px;text-transform:uppercase;margin-bottom:34px}
h1{font:900 84px/1.08 Montserrat;letter-spacing:-1px;text-shadow:0 4px 30px rgba(0,0,0,.35)}
h1.xl{font-size:104px}
.sub{font:500 42px/1.35 Inter;color:#b9c7d8;margin-top:30px}
.num{font:900 190px/1 Montserrat;color:#1fc3b3;text-shadow:0 0 60px rgba(31,195,179,.45);letter-spacing:-4px}
.line{font:800 66px Montserrat;margin-top:26px}
.box{width:840px;height:300px;border-radius:40px;border:2px solid rgba(31,195,179,.35);box-shadow:0 0 50px rgba(31,195,179,.25) inset,0 0 40px rgba(31,195,179,.18);background:rgba(8,17,31,.5)}
.wa{background:#25d366;color:#04230f;font:900 54px Montserrat;padding:22px 44px;border-radius:60px;box-shadow:0 0 60px rgba(37,211,102,.45);margin-top:46px}
.hint{font:700 34px Montserrat;color:#9fb0c4;margin-top:150px}
.vs{display:flex;gap:28px;width:960px;margin-top:20px}
.col{flex:1;border-radius:34px;padding:40px 30px;text-align:left}
.col h3{font:900 44px/1.15 Montserrat;margin-bottom:26px}
.col p{font:600 34px/1.35 Inter;margin:14px 0}
.bad{background:rgba(255,255,255,.06);border:2px solid rgba(255,255,255,.14)}
.bad h3{color:#ff8a7a}.good{background:rgba(31,195,179,.14);border:2px solid #1fc3b3}.good h3{color:#1fc3b3}
.tag{font:800 30px Montserrat;color:#ffc20e;letter-spacing:3px;margin-bottom:20px;text-transform:uppercase}
.handle{position:absolute;bottom:120px;left:0;right:0;text-align:center;font:700 30px Montserrat;color:rgba(255,255,255,.55)}
"""


def esc(s):
    return html.escape(s or "").replace("\n", "<br>")


def img_url(p):
    import base64, io
    from PIL import Image
    im = Image.open(os.path.join(REPO, p)).convert("RGB")
    im.thumbnail((1400, 2500))
    b = io.BytesIO(); im.save(b, "JPEG", quality=90)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


def layers(s):
    """Devolve (html_fundo, html_frente)."""
    k = s["kind"]
    bg = '<div class="bg"></div>'
    if k == "photo":
        pos = s.get("pos", "center")
        bg = f'<div class="photo" style="background-image:url({img_url(s["photo"])});background-position:{pos}"></div><div class="shade"></div>'
    logo = '<div class="logo"><span>M</span><span>Y</span><span>B</span></div>'
    pill = f'<div class="pill">{esc(s.get("label"))}</div>' if s.get("label") else ""
    sub = f'<div class="sub">{esc(s.get("sub"))}</div>' if s.get("sub") else ""
    t = esc(s.get("title"))
    if k == "photo":
        body = f'<div class="wrap" style="top:1060px">{pill}<h1>{t}</h1>{sub}</div>'
    elif k in ("big", "question"):
        cls = "xl" if s.get("xl") else ""
        body = f'<div class="wrap" style="top:{s.get("top", 640)}px">{pill}<h1 class="{cls}">{t}</h1>{sub}</div>'
    elif k == "teaser":
        body = (f'<div class="wrap" style="top:600px">{pill}<h1>{t}</h1>{sub}'
                f'<div class="hint" style="margin-top:110px">{esc(s.get("hint", "toque no perfil e confira ↑"))}</div></div>')
    elif k == "stat":
        body = (f'<div class="wrap" style="top:620px">{pill}<div class="num">{esc(s["num"])}</div>'
                f'<div class="line">{esc(s.get("line"))}</div>{sub}</div>')
    elif k == "versus":
        L, R = s["left"], s["right"]
        lp = "".join(f"<p>✗ {esc(x)}</p>" for x in L[1:])
        rp = "".join(f"<p>✓ {esc(x)}</p>" for x in R[1:])
        body = (f'<div class="wrap" style="top:560px;left:60px;right:60px">{pill}<h1 style="font-size:70px">{t}</h1>'
                f'<div class="vs" style="margin-top:60px"><div class="col bad"><h3>{esc(L[0])}</h3>{lp}</div>'
                f'<div class="col good"><h3>{esc(R[0])}</h3>{rp}</div></div>{sub}</div>')
    elif k in ("poll", "quiz", "ask"):
        body = (f'<div class="wrap" style="top:420px">{pill}<h1 style="font-size:78px">{t}</h1>{sub}'
                f'<div class="box" style="margin-top:110px"></div></div>')
    elif k == "cta":
        body = (f'<div class="wrap" style="top:460px">{pill}<h1>{t}</h1>{sub}'
                f'<div class="wa">(11) 98820-0543</div><div class="hint">toque no link abaixo ↓</div>'
                f'<div class="box" style="height:150px;margin-top:30px"></div></div>')
    else:
        raise ValueError(k)
    head = f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>"
    return head + bg + "</body></html>", head + logo + body + '<div class="handle">@myb.hidraulica</div></body></html>'


def render(stories, out):
    os.makedirs(out, exist_ok=True)
    tmp = tempfile.mkdtemp()
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H})
        for i, s in enumerate(stories):
            bgh, fgh = layers(s)
            bgp, fgp = f"{tmp}/{s['id']}_bg.png", f"{tmp}/{s['id']}_fg.png"
            pg.set_content(bgh); pg.wait_for_timeout(150); pg.screenshot(path=bgp)
            pg.set_content(fgh); pg.wait_for_timeout(150); pg.screenshot(path=fgp, omit_background=True)
            name = f"{s['id']}_{s['date']}_{s['time'].replace(':', 'h')}_{s['kind']}"
            mp4 = os.path.join(out, name + ".mp4")
            aud = AUDIO[i % len(AUDIO)]
            zoom = "1.0+0.06*t/6.5" if s["kind"] == "photo" else "1.0+0.02*t/6.5"
            fc = (f"[0:v]scale=w='iw*({zoom})':h='ih*({zoom})':eval=frame,crop=1080:1920,setsar=1[b];"
                  f"[1:v]format=rgba,fade=t=in:st=0.25:d=0.6:alpha=1[f];"
                  f"[b][f]overlay=x=0:y='max(0,40-80*(t-0.25))':eval=frame,fade=t=out:st=6.1:d=0.4,format=yuv420p[v]")
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-framerate", "30", "-t", str(DUR), "-i", bgp,
                            "-loop", "1", "-framerate", "30", "-t", str(DUR), "-i", fgp, "-i", aud,
                            "-filter_complex", fc, "-map", "[v]", "-map", "2:a", "-t", str(DUR),
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-r", "30",
                            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", mp4], check=True)
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "5", "-i", mp4, "-frames:v", "1",
                            "-vf", "scale=360:-1", os.path.join(out, "_thumbs", name + ".jpg")]
                           if os.makedirs(os.path.join(out, "_thumbs"), exist_ok=True) is None else [], check=True)
            print(name)
        b.close()


if __name__ == "__main__":
    spec = importlib.util.spec_from_file_location("plano", sys.argv[1])
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    only = set(sys.argv[3:])
    render([s for s in m.STORIES if not only or s["id"] in only], sys.argv[2])

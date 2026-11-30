"""Alle 33 filmpjes opnieuw in de cosy-Zweedse stijl.
Sfeerfilmpjes (20): opnieuw opgebouwd uit de bronbeelden, zonder bokeh, met de nieuwe letter, daarna kleurcorrectie.
Stopmotions (13): kleurcorrectie op de stille versie. Allemaal: nieuw startbeeld + speeldoosmuziek."""
import os, sys, subprocess, shutil
SP = "/tmp/claude-0/-home-user-stijlstudio/f55e38bf-cb55-5076-bedb-49f8c8e8917c/scratchpad/"
Z = "/tmp/claude-0/-home-user/f55e38bf-cb55-5076-bedb-49f8c8e8917c/scratchpad/zweeds/"
FONT = "/tmp/claude-0/-home-user/f55e38bf-cb55-5076-bedb-49f8c8e8917c/scratchpad/fonts/"
for d in ("raw", "films", "doorsturen", "tmp"): os.makedirs(Z + d, exist_ok=True)

exec(open(SP + "film10.py").read().split("wil = sys.argv")[0]); FILMS10 = dict(FILMS)
exec(open(SP + "nieuwefilms.py").read().split("wil = sys.argv")[0])
maak_film = maak
exec(open(SP + "afwerk.py").read().split("doorsturen = ")[0]); maak_muziek = maak
for k, v in MUZIEK.items(): KEUZE["film-" + k] = v
UIT = Z + "raw/"
CURSIEF = lambda n: ImageFont.truetype(FONT + "ebg1.ttf", n)
GEWOON = lambda n: ImageFont.truetype(FONT + "ebg2.ttf", n)
WIT = (250, 246, 238)

def label_z(tekst, sub=None):
    h = 150 if sub else 112
    t = Image.new("RGBA", (W, h), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
    sch = Image.new("RGBA", t.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sch)
    x, f = 48, CURSIEF(62)
    ds.text((x + 2, 29), tekst, font=f, fill=(0, 0, 0, 210))
    if sub: ds.text((x + 2, 106), sub.upper(), font=GEWOON(19), fill=(0, 0, 0, 200))
    t.alpha_composite(sch.filter(ImageFilter.GaussianBlur(5)))
    d.line((x + 2, 16, x + 58, 16), fill=WIT + (235,), width=2)
    d.text((x, 26), tekst, font=f, fill=WIT + (255,))
    if sub: d.text((x + 2, 104), sub.upper(), font=GEWOON(19), fill=WIT + (230,))
    return t

GRADE = ("eq=saturation=0.74:contrast=1.06:brightness=-0.03:gamma=0.98,"
         "colorbalance=rs=0.03:gs=0.0:bs=-0.04:rm=0.02:bm=-0.02:rh=0.03:bh=-0.05,"
         "vignette=angle=PI/4.3,noise=alls=7:allf=t")
def ffm(*a): subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *a], check=True)
def maat(mp4):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", mp4], capture_output=True, text=True).stdout.strip()
    return tuple(int(x) for x in o.split(","))

def startbeeld_z(naam, titel, dagtekst, stil, t):
    w, h = maat(stil); still = Z + "tmp/still.jpg"
    ffm("-ss", str(t), "-i", stil, "-frames:v", "1", "-q:v", "3", still)
    poster = Image.open(still).convert("RGB"); poster.save(Z + "films/" + naam + ".jpg", quality=82)   # poster in de app, zonder tekst
    bg = poster.filter(ImageFilter.GaussianBlur(2)).convert("RGBA")
    s = w / 800
    gr = Image.new("RGBA", (w, h), (0, 0, 0, 0)); dg = ImageDraw.Draw(gr)
    for y in range(h): dg.line((0, y, w, y), fill=(12, 10, 8, int(200 * max(0, (y / h - .25) / .75) ** 1.3)))
    bg.alpha_composite(gr)
    d = ImageDraw.Draw(bg); x = int(48 * s)
    soort = "Sfeerfilmpje" if naam.startswith("film-") else "Stopmotion"
    d.text((x, h - int(205 * s)), soort.upper(), font=GEWOON(int(18 * s)), fill=WIT + (200,))
    f = CURSIEF(int(64 * s))
    while f.getlength(titel) > w - 2 * x: f = CURSIEF(int(f.size * .92))
    d.text((x, h - int(178 * s)), titel, font=f, fill=WIT + (255,))
    d.line((x, h - int(86 * s), x + int(58 * s), h - int(86 * s)), fill=WIT + (220,), width=max(1, int(2 * s)))
    d.text((x, h - int(70 * s)), f"Family Crazy Adventskalender · {dagtekst}", font=GEWOON(int(20 * s)), fill=WIT + (220,))
    png = Z + "tmp/kaart.png"; bg.convert("RGB").save(png); return png

def afwerken(naam, titel, dagtekst, stil, posterT, doornaam):
    png = startbeeld_z(naam, titel, dagtekst, stil, posterT)
    tmp = Z + "tmp/tmp.mp4"
    ffm("-loop", "1", "-framerate", "24", "-t", "2.5", "-i", png, "-i", stil, "-filter_complex",
        "[0:v]format=yuv420p,setsar=1[a];[1:v]fps=24,format=yuv420p,setsar=1[b];[a][b]xfade=transition=fade:duration=0.6:offset=1.9[v]",
        "-map", "[v]", "-c:v", "libx264", "-crf", "23", "-preset", "slow", "-pix_fmt", "yuv420p", tmp)
    sec = duur(tmp); l, tempo, oc, mi, be = KEUZE[naam]
    wav = Z + "tmp/m.wav"; schrijf(wav, maak_muziek(l, sec, tempo, oc, mi, be))
    ffm("-i", tmp, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "96k", "-shortest", "-movflags", "+faststart", Z + "films/" + naam + ".mp4")
    shutil.copy(Z + "films/" + naam + ".mp4", Z + "doorsturen/" + doornaam + ".mp4")
    print("klaar", naam, round(sec, 1), "s", flush=True)

DAG = {n: (i + 1, t) for i, (n, t) in enumerate(DAGEN)}
SNEEUW10 = ("intro", "groningen", "sleeperig", "piekfijn", "kerstraak", "lampjes", "drienachten")
wil = set(sys.argv[1:])
alle = [(k, FILMS10[k][0], FILMS10[k][1], k in SNEEUW10) for k in FILMS10] + [(k, v[0], v[1], v[2]) for k, v in NIEUW.items()]
for k, shots, titels, sneeuw_ in alle:
    naam = "film-" + k
    if wil and naam not in wil: continue
    maak_film(naam, shots, [(label_z(t, s), a, b, H - 150 if not s else H - 178) for t, s, a, b, y in titels], met_sneeuw=sneeuw_, bokeh_aan=False)
    stil = Z + "tmp/stil-" + naam + ".mp4"
    ffm("-i", Z + "raw/" + naam + ".mp4", "-vf", GRADE, "-c:v", "libx264", "-crf", "22", "-preset", "slow", "-pix_fmt", "yuv420p", stil)
    if naam in DAG: dag, titel = DAG[naam]; afwerken(naam, titel, f"dag {dag}", stil, 5.5, f"Dag {dag:02d} - {titel.replace('?', '').replace('/', '-')}")
    else: titel = titels[0][0]; afwerken(naam, titel, "sfeer", stil, 5.5, f"Sfeer - {titel}")
for naam, titel in DAGEN:
    if not naam.startswith("stop-") or (wil and naam not in wil): continue
    stil = Z + "tmp/stil-" + naam + ".mp4"
    ffm("-i", SP + "stil-" + naam + ".mp4", "-vf", GRADE, "-c:v", "libx264", "-crf", "22", "-preset", "slow", "-pix_fmt", "yuv420p", stil)
    dag = DAG[naam][0]; afwerken(naam, titel, f"dag {dag}", stil, duur(stil) * .66, f"Dag {dag:02d} - {titel.replace('?', '').replace('/', '-')}")
print("ALLES KLAAR", flush=True)

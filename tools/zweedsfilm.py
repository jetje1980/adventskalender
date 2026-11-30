"""Filmpjes in de cosy-Zweedse stijl: geen bokeh-bolletjes, geen crème kaartjes,
witte schreefletter linksonder met een dun lijntje, gedempte kleuren, filmkorrel en een donkerder rand."""
import os, sys, subprocess, shutil
SP = "/tmp/claude-0/-home-user-stijlstudio/f55e38bf-cb55-5076-bedb-49f8c8e8917c/scratchpad/"
FONT = "/tmp/claude-0/-home-user/f55e38bf-cb55-5076-bedb-49f8c8e8917c/scratchpad/fonts/"
UITMAP = "/tmp/claude-0/-home-user/f55e38bf-cb55-5076-bedb-49f8c8e8917c/scratchpad/zweeds/"
os.makedirs(UITMAP, exist_ok=True)
exec(open(SP + "nieuwefilms.py").read().split("wil = sys.argv")[0])   # NIEUW, MUZIEK, en via film10: maak, label, K, F, W, H
UIT = UITMAP
CURSIEF = lambda n: ImageFont.truetype(FONT + "ebg1.ttf", n)
GEWOON = lambda n: ImageFont.truetype(FONT + "ebg2.ttf", n)

def label(tekst, sub=None, breed=None):   # vervangt het crème kaartje
    h = 150 if sub else 112
    t = Image.new("RGBA", (W, h), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
    sch = Image.new("RGBA", t.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sch)
    x, f = 48, CURSIEF(62)
    ds.text((x + 2, 29), tekst, font=f, fill=(0, 0, 0, 210))
    if sub: ds.text((x + 2, 106), sub.upper(), font=GEWOON(19), fill=(0, 0, 0, 200))
    t.alpha_composite(sch.filter(ImageFilter.GaussianBlur(5)))
    d.line((x + 2, 16, x + 58, 16), fill=(246, 241, 232, 235), width=2)
    d.text((x, 26), tekst, font=f, fill=(250, 246, 238, 255))
    if sub: d.text((x + 2, 104), sub.upper(), font=GEWOON(19), fill=(246, 241, 232, 230))
    return t

GRADE = ("eq=saturation=0.74:contrast=1.06:brightness=-0.03:gamma=0.98,"
         "colorbalance=rs=0.03:gs=0.0:bs=-0.04:rm=0.02:bm=-0.02:rh=0.03:bh=-0.05,"
         "vignette=angle=PI/4.3,noise=alls=7:allf=t")

wil = sys.argv[1:] or ["kerstdorp"]
for naam in wil:
    shots, titels, sneeuw_ = NIEUW[naam]
    maak("film-" + naam, shots, [(label(t, s), a, b, H - 150 if not s else H - 178) for t, s, a, b, y in titels], met_sneeuw=sneeuw_, bokeh_aan=False)
    bron = UITMAP + "film-" + naam + ".mp4"
    l, tempo, oc, mi, be = MUZIEK[naam]
    exec(open(SP + "muziek.py").read().split("KEUZE = {")[0])
    stil = UITMAP + "stil.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", bron, "-vf", GRADE, "-c:v", "libx264", "-crf", "22", "-preset", "slow", "-pix_fmt", "yuv420p", stil], check=True)
    sec = duur(stil); wav = UITMAP + "m.wav"; schrijf(wav, maak(l, sec, tempo, oc, mi, be))
    uit = UITMAP + f"Zweeds - {naam}.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", stil, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "96k", "-shortest", "-movflags", "+faststart", uit], check=True)
    print("klaar", uit)

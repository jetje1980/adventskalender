"""Persoonlijke filmpjes (Frederique, Steijn) in de cosy-Zweedse stijl. Alles blijft in de privé-map, nooit in de repo."""
import sys
SP = "/tmp/claude-0/-home-user-stijlstudio/f55e38bf-cb55-5076-bedb-49f8c8e8917c/scratchpad/"
ZOUD = "/tmp/claude-0/-home-user/f55e38bf-cb55-5076-bedb-49f8c8e8917c/scratchpad/zweeds/"
PRIVE = "/tmp/claude-0/-home-user/f55e38bf-cb55-5076-bedb-49f8c8e8917c/scratchpad/prive/zweeds/"
bron = open(SP + "zweeds_alles.py").read().split("DAG = {n:")[0].replace(ZOUD, PRIVE)
exec(bron); k = 1.17   # k werd overschreven door een lus in zweeds_alles; label_z, GRADE, startbeeld_z, afwerken, maak_film, H ... met alles naar PRIVE
FOTO = "/tmp/claude-0/-home-user/f55e38bf-cb55-5076-bedb-49f8c8e8917c/images/"
GRON = "/tmp/claude-0/-home-user/f55e38bf-cb55-5076-bedb-49f8c8e8917c/scratchpad/teaser/gron/"

def maak_prive(naam, shots, titels, titel_start, dagtekst, posterT, liedje, doornaam):
    KEUZE[naam] = liedje
    maak_film(naam, shots, [(label_z(t, s), a, b, (y if y is not None else (H - 150 if not s else H - 178))) for t, s, a, b, y in titels], met_sneeuw=True, bokeh_aan=False)
    stil = PRIVE + "tmp/stil-" + naam + ".mp4"
    ffm("-i", PRIVE + "raw/" + naam + ".mp4", "-vf", GRADE, "-c:v", "libx264", "-crf", "22", "-preset", "slow", "-pix_fmt", "yuv420p", stil)
    afwerken(naam, titel_start, dagtekst, stil, posterT, doornaam)

wil = sys.argv[1:] or ["fre", "steijn"]
if "fre" in wil:
    rad1, rad2 = Image.open(GRON + "010.png").convert("RGB"), Image.open(GRON + "030.png").convert("RGB")
    shots = [(rad1, 2.8, 1.0, 1.15, 0, 0), (F("d1b75f90", (0, 555, 923, 1600)), 2.6, 1.12, 1.0, .2, 0), (K("cadeaus"), 2.6, 1.0, 1.15, -.2, 0),
             (F("839938e6", (0, 620, 923, 1310)), 2.6, 1.1, 1.0, 0, .2), (rad2, 2.6, 1.0, 1.15, 0, 0), (K("kerstkamer"), 3.0, 1.12, 1.0, 0, 0)]
    T = [("Vandaag. Lissabon.", "voor Frederique", .4, 2.4, None), ("Je dacht: morgen pas.", None, 2.5, 4.2, None),
         ("€ 30 op je rekening.", None, 4.4, 6.1, None), ("Ontbijt of lunch. Met Steijn.", None, 6.3, 8.0, None),
         ("En een rondje reuzenrad.", None, 8.2, 9.9, None), ("Stuur een filmpje.", "liefs, mama", 10.1, 12.4, None)]
    maak_prive("film-frederique-dag1", shots, T, "Verrassing", "dag 1", 2.45, ("jingle", 132, 0, False, True), "Frederique - verrassing Lissabon")
if "steijn" in wil:
    open_ = warm(Image.open(FOTO + "1.jpg").convert("RGB"), .95); dicht = warm(Image.open(FOTO + "2.jpg").convert("RGB"), .95)
    shots = [(dicht.crop((0, 250, 1500, 1500)), 3.0, 1.0, 1.15, 0, -.2), (open_, 2.8, 1.12, 1.0, 0, 0),
             (open_.crop((1000, 650, 2000, 1500)), 2.8, 1.0, 1.15, .2, .2), (open_.crop((40, 560, 1080, 1380)), 3.2, 1.0, 1.1, 0, .3)]
    T = [("Deze koffer.", "is voor jou, Steijn", .4, 2.6, None), ("Elke dag één pakje.", None, 2.8, 4.7, None),
         ("Op nummer. Niet spieken.", None, 4.9, 6.8, None), ("Raad eens.", "liefs, mama", 7.3, 9.8, 18)]
    maak_prive("film-steijn-dag1", shots, T, "Voor Steijn", "dag 1", 2.7, ("wewish", 124, 0, False, True), "Steijn - adventskoffer")
print("PRIVE KLAAR")

#!/usr/bin/env python3
"""v3 final layout: top-3 heroes (image top), 8 regions (lead card image-right)."""
from PIL import Image, ImageDraw, ImageFont
import os

D = os.path.dirname(os.path.abspath(__file__))
SC = os.path.join(D, "scenes")
W = H = 1024
NAVY = (16, 32, 64)
CREAM = (250, 247, 240)
YELLOW = (250, 205, 60)
GREY = (95, 95, 95)
RULE = (205, 200, 190)
WHITE = (255, 255, 255)
INK = (25, 25, 25)
ACC = (196, 52, 44)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
MAST = "/usr/share/fonts/truetype/noto/NotoSerif-Black.ttf"

def F(p, s): return ImageFont.truetype(p, s)

img = Image.new("RGB", (W, H), CREAM)
dr = ImageDraw.Draw(img)

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if dr.textlength(t, font=font) <= maxw: cur = t
        else:
            if cur: lines.append(cur)
            cur = wd
    if cur: lines.append(cur)
    return lines

def fit_whole(path, box_w, box_h):
    """Whole image inside box, background fills the rest (no cropping)."""
    pic = Image.open(path).convert("RGB")
    pic.thumbnail((box_w, box_h), Image.LANCZOS)
    canvas = Image.new("RGB", (box_w, box_h), (243, 240, 233))
    canvas.paste(pic, ((box_w - pic.width) // 2, (box_h - pic.height) // 2))
    return canvas

def fit_image(path, box_w, box_h):
    """Center-crop to fill the box (keeps subject, no distortion)."""
    pic = Image.open(path).convert("RGB")
    scale = max(box_w / pic.width, box_h / pic.height)
    pic = pic.resize((round(pic.width * scale), round(pic.height * scale)), Image.LANCZOS)
    x0 = (pic.width - box_w) // 2
    y0 = (pic.height - box_h) // 2
    return pic.crop((x0, y0, x0 + box_w, y0 + box_h))

# ---- masthead ----
dr.rectangle([0, 0, W, 100], fill=NAVY)
dr.text((16, 2), "The World Today", font=F(MAST, 58), fill=WHITE)
dr.text((18, 66), "ALL THE DAY'S NEWS IN ONE IMAGE", font=F(SANS_B, 13.5), fill=YELLOW)
for i, (txt, fnt, col) in enumerate([("THURSDAY", F(SANS_B, 19), WHITE),
                                     ("3 DECEMBER 2026", F(SANS_B, 19), WHITE),
                                     ("38 stories · 8 regions · No. 337", F(SANS, 13.5), YELLOW)]):
    w = dr.textlength(txt, font=fnt)
    dr.text((W - 16 - w, 8 + i * 25), txt, font=fnt, fill=col)
dr.rectangle([0, 100, W, 103], fill=YELLOW)

# ---- top 3 heroes: image top, text below ----
HEROES = [
    ("Russia strikes kill 25 in Ukraine",
     "Russian missiles and drones hit cities across Ukraine overnight; Kyiv officials say 25 people were killed and a German embassy building was damaged.",
     "scene-ukraine.png", "KYIV"),
    ("Xi and Kim deepen ties",
     "Kim Jong Un's state visit to China ended with pledges of closer ties; Seoul says Beijing gave no nod to North Korean nuclear weapons.",
     "scene-xikim.png", "BEIJING"),
    ("Record El Niño, Nov heat +2.05°C",
     "November was the hottest on record at 2.05°C above pre-industrial levels; the WMO says this El Niño is the strongest since 1950 and may run into 2027.",
     "scene-elnino.png", "GENEVA"),
]
HY, HH = 112, 178
HW = (W - 32 - 2 * 10) // 3
for i, (head, intro, fn, place) in enumerate(HEROES):
    x = 16 + i * (HW + 10)
    dr.rectangle([x, HY, x + HW, HY + HH], fill=WHITE, outline=NAVY, width=2)
    img.paste(fit_image(os.path.join(SC, fn), HW - 4, 94), (x + 2, HY + 2))
    dr.rectangle([x + 2, HY + 96, x + HW - 2, HY + 98], fill=ACC)
    cy = HY + 102
    dr.text((x + 8, cy), place, font=F(SANS_B, 10.5), fill=ACC); cy += 15
    for line in wrap(head, F(SERIF_B, 19), HW - 16)[:2]:
        dr.text((x + 8, cy), line, font=F(SERIF_B, 19), fill=INK); cy += 22
    for line in wrap(intro, F(SANS, 11.5), HW - 16)[:3]:
        dr.text((x + 8, cy), line, font=F(SANS, 11.5), fill=GREY); cy += 14

# ---- regions: lead card (text left, image right ~40%), briefs below ----
REGIONS = [
    ("NORTH AMERICA", ("Warren Buffett dies at 96", "The Oracle of Omaha has died at 96; Berkshire Hathaway's succession is now in focus.", "scene-buffett.png"), [
        ("Supreme Court split on AR-15 bans", "AP: justices divided on state bans"),
        ("Fort Hood killer fights execution", "Hasan asks halt to 5 Dec execution"),
        ("Senate passes Epstein files bill", "Victims may sue for record release"),
        ("California storm floods, 1 dead", "Rain submerges cars; mudslides"),
        ("Trump clears Syria for US aid", "Arms sales need Congress: reports"),
    ]),
    ("EUROPE", ("Denmark–France nuclear plan", "Frederiksen met Macron in Paris to advance a joint nuclear energy plan.", "scene-nuclear.png"), [
        ("Norway ousts Nobel Peace chair", "Ruling party moves, BBC says"),
        ("UK petrol falls record 16p", "Biggest monthly drop on record"),
        ("Serbia oil firm seeks US waiver", "Russian-owned NIS asks extension"),
        ("Rubio: Ukraine war could spread", "Warns war could reach NATO land"),
    ]),
    ("MIDDLE EAST", ("Houthi debris hits Riyadh, 4 hurt", "Missile shrapnel fell on the Saudi capital; officials say four people were hurt.", "scene-houthi.png"), [
        ("Eisenkot nears Israeli government", "Bloc without Netanyahu: reports"),
        ("Oil above $95 on Hormuz clashes", "Brent holds after 5% two-day gain"),
        ("UN: Israel may have committed crimes", "UN says, over Lebanon; contested"),
    ]),
    ("EAST ASIA", ("Nvidia lawyer contradicts Huang", "US lawmakers say Nvidia's lawyer contradicted CEO Jensen Huang on China chip exports.", "scene-nvidia.png"), [
        ("Seoul: no China nod to nuke North", "Seoul says after Xi–Kim summit"),
        ("S. Korea upholds first lady jail", "5 years for Kim Keon Hee, gift case"),
        ("China forms chemicals giant", "New SOE, advanced materials: Xinhua"),
        ("Tokyo rejects China provocation claim", "Both sides say, East China Sea"),
        ("Yen near 160 as US–Japan talks loom", "Highest since Mar 2025"),
    ]),
    ("SOUTH ASIA", ("India passes delimitation bill", "Parliament passed the bill with a 33% women's quota; the electoral map is frozen to 2051.", "scene-india.png"), [
        ("India GDP grows 7.9% in Q2", "Industry strong, farming weak"),
        ("Nepal flood toll rises to 5,366", "August floods; glacier collapse"),
        ("India reactor first criticality", "700 MW Rawatbhata milestone"),
    ]),
    ("AFRICA", ("UN: famine flashing red in Horn", "The UN warns of famine in Somalia and the Sudans, with a $2.8bn funding gap.", "scene-famine.png"), [
        ("Hakimi African Player of Year", "Morocco star wins CAF award again"),
        ("Nigeria passes 66tn naira budget", "Revised 2026 budget approved"),
        ("Migrant boat capsizes off Mauritania", "Hundreds feared dead, IOM says"),
    ]),
    ("SOUTH AMERICA", ("Lula presses Mercosur unity", "Brazil's Lula says the bloc must negotiate jointly as one.", "scene-mercosur.png"), [
        ("Brazil economy shrinks 0.4% in Q3", "First shrink since 2021: IBGE"),
        ("El Niño floods swamp Peru, Ecuador", "Emergency in hundreds of districts"),
    ]),
    ("OCEANIA", ("NZ election deadlocked 65–65", "130 seats split evenly; recounts have been sought.", "scene-nzelection.png"), [
        ("Queensland quake 5.3 off Mackay", "No damage; no tsunami threat"),
        ("NZ hedgehog treks record 4km", "One night; scientists track HH7"),
    ]),
]
ALSO = [
    "Europa Clipper flies past Earth", "China launches space lab prototype",
    "Pochettino: worst Man Utd start in 105 yrs", "Gukesh draws game 7, trails Sindarov",
    "40 elephants die in Kalahari desert", "Kim calls for more nuclear launch ways",
]

COLW = 488
COLX = [16, 520]
LEAD_H = 76
BRIEF_H = 13

def draw_region(region, x, y):
    name, lead, briefs = region
    bh = 24 + LEAD_H + len(briefs) * BRIEF_H + 6
    dr.rectangle([x, y, x + COLW, y + bh], fill=WHITE, outline=NAVY, width=2)
    dr.rectangle([x, y, x + COLW, y + 24], fill=NAVY)
    dr.text((x + 10, y + 2), name, font=F(SANS_B, 17), fill=WHITE)
    cnt = str(len(briefs) + 1)
    dr.text((x + COLW - 10 - dr.textlength(cnt, font=F(SANS_B, 15)), y + 3), cnt, font=F(SANS_B, 15), fill=WHITE)
    # lead card: text left 60%, image right 40%
    head, intro, fn = lead
    iw = 176
    img.paste(fit_whole(os.path.join(SC, fn), iw - 6, LEAD_H - 6), (x + COLW - iw + 2, y + 27))
    tw = COLW - iw - 16
    cy = y + 28
    for line in wrap(head, F(SERIF_B, 16), tw)[:2]:
        dr.text((x + 10, cy), line, font=F(SERIF_B, 16), fill=INK); cy += 19
    for line in wrap(intro, F(SANS, 11), tw)[:3]:
        dr.text((x + 10, cy), line, font=F(SANS, 11), fill=GREY); cy += 13
    cy = y + 24 + LEAD_H + 3
    dr.rectangle([x + 10, cy - 3, x + COLW - 10, cy - 2], fill=RULE)
    for head2, sub in briefs:
        dr.rectangle([x + 10, cy + 4, x + 16, cy + 10], fill=ACC)
        dr.text((x + 22, cy), head2, font=F(SERIF_B, 13), fill=INK)
        w2 = dr.textlength(head2, font=F(SERIF_B, 13))
        dr.text((x + 26 + w2, cy + 1), "— " + sub, font=F(SANS, 10.5), fill=GREY)
        cy += BRIEF_H
    return bh

ly = HY + HH + 10
for r in REGIONS[:4]: ly += draw_region(r, COLX[0], ly) + 7
ry = HY + HH + 10
for r in REGIONS[4:]: ry += draw_region(r, COLX[1], ry) + 7

# also today under right column
ah = 26 + 2 * 15 + 6
dr.rectangle([COLX[1], ry, COLX[1] + COLW, ry + ah], fill=NAVY)
dr.text((COLX[1] + 10, ry + 3), "ALSO TODAY", font=F(SANS_B, 16), fill=YELLOW)
for i, line in enumerate(ALSO):
    cx = COLX[1] + 10 + (i % 3) * 160
    cy = ry + 26 + (i // 3) * 15
    dr.rectangle([cx, cy + 4, cx + 5, cy + 9], fill=YELLOW)
    dr.text((cx + 9, cy), line[:26], font=F(SANS, 10), fill=WHITE)

# ---- footer ----
dr.rectangle([0, H - 32, W, H], fill=NAVY)
t1 = "EVERY STORY ABOVE HAPPENED ON THURSDAY 3 DECEMBER 2026"
dr.text(((W - dr.textlength(t1, font=F(SANS_B, 13.5))) / 2, H - 29), t1, font=F(SANS_B, 13.5), fill=WHITE)
t2 = "Sources: Reuters · AP · AFP · BBC · Bloomberg · Kyodo · Yonhap · Xinhua"
dr.text(((W - dr.textlength(t2, font=F(SANS, 10))) / 2, H - 14), t2, font=F(SANS, 10), fill=YELLOW)

out = os.path.join(D, "entry-v3.png")
img.save(out, optimize=True)
print(out, os.path.getsize(out), "bytes; left ends", ly, "right ends", ry + ah)

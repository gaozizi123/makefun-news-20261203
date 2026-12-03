"""Flat pictogram icons drawn with PIL shapes, supersampled 3x for smooth edges."""
from PIL import Image, ImageDraw

INK = (28, 42, 74)
ACC = (196, 52, 44)
TINT = (232, 236, 244)
S = 3  # supersample
B = 28  # final size
N = B * S

def _canvas():
    im = Image.new("RGB", (N, N), TINT)
    return im, ImageDraw.Draw(im)

def _done(im):
    return im.resize((B, B), Image.LANCZOS)

def icon(kind):
    im, d = _canvas()
    u = N / 28.0  # unit
    def R(x0, y0, x1, y1, fill=INK): d.rectangle([x0*u, y0*u, x1*u, y1*u], fill=fill)
    def E(x0, y0, x1, y1, fill=INK, outline=None, w=1): d.ellipse([x0*u, y0*u, x1*u, y1*u], fill=fill, outline=outline, width=int(w*u))
    def P(pts, fill=INK): d.polygon([(x*u, y*u) for x, y in pts], fill=fill)
    def L(pts, fill=INK, w=2): d.line([(x*u, y*u) for x, y in pts], fill=fill, width=int(w*u))
    def A(x0, y0, x1, y1, a0, a1, fill=INK, w=2): d.arc([x0*u, y0*u, x1*u, y1*u], a0, a1, fill=fill, width=int(w*u))

    if kind == "scales":  # court / justice
        R(13, 5, 15, 21); R(9, 21, 19, 23); R(6, 6, 22, 7.6)
        L([(8, 7), (5.5, 13)]); L([(8, 7), (10.5, 13)]); P([(4, 13), (12, 13), (10, 16.5), (6, 16.5)], ACC)
        L([(20, 7), (17.5, 13)]); L([(20, 7), (22.5, 13)]); P([(16, 13), (24, 13), (22, 16.5), (18, 16.5)], ACC)
        E(12.6, 3.4, 15.4, 6.2, ACC)
    elif kind == "bars":  # jail / execution
        R(5, 4, 23, 6); R(5, 22, 23, 24)
        for x in (7, 11, 15, 19): R(x, 6, x + 1.8, 22)
    elif kind == "doc":  # files / bill
        R(8, 4, 20, 24, (255, 255, 255)); d.rectangle([8*u, 4*u, 20*u, 24*u], outline=INK, width=int(1.4*u))
        P([(20, 4), (20, 9), (15, 4)], TINT)
        for y in (11, 14, 17): R(10.5, y, 17.5, y + 1.4, ACC)
    elif kind == "wave":  # flood / sea
        for i, y in enumerate((10, 15, 20)):
            pts = [(4 + j * 2, y + (2 if j % 2 else -2)) for j in range(11)]
            L(pts, INK if i != 1 else ACC, 2.2)
    elif kind == "handshake":  # aid / unity / summit
        P([(3, 9), (11, 9), (14, 13), (9, 17), (4, 14)], INK)
        P([(25, 9), (17, 9), (14, 13), (19, 17), (24, 14)], ACC)
        R(3, 7, 6, 11); R(22, 7, 25, 11)
        L([(10, 17), (13, 20)], INK, 2); L([(18, 17), (15, 20)], ACC, 2)
    elif kind == "atom":  # nuclear
        E(12, 12, 16, 16, ACC)
        for a in (0, 60, 120):
            d.ellipse([5*u, 10.5*u, 23*u, 17.5*u], outline=INK, width=int(1.3*u))
            im = im.rotate(a, resample=Image.BICUBIC, center=(14*u, 14*u))
            d = ImageDraw.Draw(im)
    elif kind == "medal":  # nobel / award
        P([(10, 3), (14, 11), (18, 3), (20, 3), (14, 13), (8, 3)], ACC)
        E(8.5, 12, 19.5, 23, (240, 190, 60), INK, 1.2)
        P([(14, 14.5), (15.2, 17), (17.8, 17.2), (15.8, 18.8), (16.4, 21.4), (14, 19.8), (11.6, 21.4), (12.2, 18.8), (10.2, 17.2), (12.8, 17)], INK)
    elif kind == "fuel":  # petrol
        R(7, 5, 17, 23); R(9.5, 8, 14.5, 13, TINT)
        P([(17, 9), (21, 12), (21, 20), (19, 20), (19, 13), (17, 11)], ACC)
        R(6, 23, 18, 24.5)
    elif kind == "barrel":  # oil
        R(8, 5, 20, 23); R(8, 9, 20, 10.6, ACC); R(8, 17, 20, 18.6, ACC)
        E(8, 3.6, 20, 6.4, INK); E(8, 21.6, 20, 24.4, INK)
    elif kind == "missile":  # strikes / launch
        P([(20, 4), (23, 7), (13, 17), (10, 14)], INK)
        P([(10, 14), (13, 17), (8, 20), (6, 18)], ACC)
        P([(13, 17), (16, 15), (18, 19), (15, 21)], ACC)
        L([(5, 21), (9, 17)], ACC, 2.4); L([(7, 24), (11, 20)], ACC, 2.4)
    elif kind == "govt":  # government building
        P([(14, 3), (25, 9), (3, 9)], ACC)
        for x in (5.5, 10, 14.5, 19): R(x, 11, x + 2.2, 20)
        R(3, 20, 25, 22); R(4, 22.5, 24, 24)
    elif kind == "flags":  # summit / diplomacy
        R(7, 4, 8.4, 24); P([(8.4, 4.5), (17, 6.5), (8.4, 9)], ACC)
        R(19.6, 4, 21, 24); P([(19.6, 4.5), (11, 6.5), (19.6, 9)], INK)
        R(5, 23.4, 23, 24.6)
    elif kind == "factory":  # chemicals giant
        R(4, 13, 15, 23); R(15, 16, 24, 23)
        R(6, 6, 8.4, 13); R(10.5, 8, 12.9, 13)
        E(5, 2.6, 10, 6.4, (170, 178, 195)); E(9.5, 4.4, 14.5, 8.2, (170, 178, 195))
        for x in (6.5, 10, 17, 20.5): R(x, 17.5, x + 2, 20, ACC)
    elif kind == "yen":  # currency
        E(5, 5, 23, 23, (240, 190, 60), INK, 1.4)
        L([(10, 9), (14, 14)], INK, 2); L([(18, 9), (14, 14)], INK, 2); L([(14, 14), (14, 20)], INK, 2)
        L([(11, 15.5), (17, 15.5)], INK, 1.8); L([(11, 18), (17, 18)], INK, 1.8)
    elif kind == "ballot":  # election / vote
        R(6, 13, 22, 23); R(9, 13, 19, 15.4, TINT)
        R(10, 4, 18, 13, (255, 255, 255)); d.rectangle([10*u, 4*u, 18*u, 13*u], outline=INK, width=int(1.2*u))
        L([(12, 8.5), (13.6, 10.5), (16.4, 6.5)], ACC, 2)
    elif kind == "chart_up":
        L([(5, 5), (5, 23), (24, 23)], INK, 2)
        L([(7, 19), (12, 14), (16, 16), (22, 8)], ACC, 2.6)
        P([(22, 5), (24.5, 8.5), (19.5, 9)], ACC)
    elif kind == "chart_down":
        L([(5, 5), (5, 23), (24, 23)], INK, 2)
        L([(7, 9), (12, 14), (16, 12), (22, 20)], ACC, 2.6)
        P([(22, 23), (24.5, 19.5), (19.5, 19)], ACC)
    elif kind == "quake":  # earthquake
        P([(3, 20), (9, 20), (11, 14), (14, 22), (16, 15), (19, 20), (25, 20), (25, 24), (3, 24)], INK)
        L([(11, 6), (13, 10), (11, 13)], ACC, 2); L([(17, 5), (19, 9), (17, 12)], ACC, 2)
    elif kind == "hedgehog":
        E(6, 10, 22, 20, INK)
        P([(20, 12), (25, 15), (20, 18)], (240, 205, 160))
        E(21.5, 13.6, 23, 15.1, INK)
        for x, y in ((8, 10), (11, 8.6), (14, 8.2), (17, 8.8)):
            L([(x, y + 2), (x - 1, y)], ACC, 1.8)
        R(9, 20, 11, 22.4); R(16, 20, 18, 22.4)
    elif kind == "wheat":  # famine / food
        L([(14, 24), (14, 8)], INK, 2)
        for y in (9, 13, 17):
            P([(14, y + 3), (9, y), (14, y - 1)], ACC); P([(14, y + 3), (19, y), (14, y - 1)], ACC)
        L([(10, 24), (18, 24)], INK, 2)
    elif kind == "trophy":
        P([(9, 5), (19, 5), (18, 13), (10, 13)], (240, 190, 60))
        A(5, 6, 11, 13, 90, 270, INK, 2); A(17, 6, 23, 13, 270, 90, INK, 2)
        R(13, 13, 15, 18); R(9.5, 18, 18.5, 20); R(8, 20, 20, 22)
    elif kind == "coins":  # budget / money
        E(6, 14, 20, 21, (240, 190, 60), INK, 1.2); E(8, 8, 22, 15, (240, 190, 60), INK, 1.2)
        d.text((13.2*u, 9.4*u), "$", fill=INK, font=None)
    elif kind == "boat":  # migrant boat
        P([(4, 16), (24, 16), (20, 22), (8, 22)], ACC)
        R(13.2, 6, 14.6, 16); P([(14.6, 6.5), (21, 14), (14.6, 14)], (255, 255, 255))
        d.polygon([(14.6*u, 6.5*u), (21*u, 14*u), (14.6*u, 14*u)], outline=INK, width=int(1.1*u))
        L([(3, 24.5), (9, 22.8), (15, 24.5), (21, 22.8), (25, 24.5)], INK, 2)
    elif kind == "rocket":  # space
        P([(14, 3), (18, 10), (18, 18), (10, 18), (10, 10)], INK)
        E(12.4, 9, 15.6, 12.2, TINT)
        P([(10, 14), (6, 20), (10, 19)], ACC); P([(18, 14), (22, 20), (18, 19)], ACC)
        P([(12, 18), (16, 18), (14, 24)], (240, 150, 50))
    elif kind == "flask":  # lab / reactor
        L([(11, 4), (17, 4)], INK, 2.4); L([(12, 4), (12, 11), (7, 22), (21, 22), (16, 11), (16, 4)], INK, 2)
        P([(9.6, 16), (18.4, 16), (20.4, 21.4), (7.6, 21.4)], ACC)
        E(12.6, 18, 14.2, 19.6, TINT); E(15.4, 19, 16.6, 20.2, TINT)
    elif kind == "ball":  # football
        E(5, 5, 23, 23, (255, 255, 255), INK, 1.4)
        P([(14, 10.5), (17, 12.6), (15.9, 16), (12.1, 16), (11, 12.6)], INK)
        L([(14, 10.5), (14, 6.5)], INK, 1.4); L([(17, 12.6), (21, 11)], INK, 1.4); L([(11, 12.6), (7, 11)], INK, 1.4)
        L([(15.9, 16), (17.5, 20)], INK, 1.4); L([(12.1, 16), (10.5, 20)], INK, 1.4)
    elif kind == "chess":
        E(11, 5, 17, 10, INK); R(10, 10, 18, 13); P([(9, 13), (19, 13), (17.5, 20), (10.5, 20)], INK)
        R(8, 20, 20, 22.4); E(12.8, 3.2, 15.2, 5.6, ACC)
    elif kind == "elephant":
        E(6, 9, 20, 19, INK); E(17, 8, 24, 15, INK)
        P([(22, 13), (25.5, 19), (23.5, 20), (21, 15)], INK)
        E(18.6, 10.4, 20, 11.8, TINT)
        R(8, 18, 10.4, 23); R(15, 18, 17.4, 23)
        P([(6.5, 10), (4, 14), (6.5, 15)], ACC)
    elif kind == "thermo":  # heat / el nino
        R(12, 3, 16, 17); E(10, 15, 18, 24, ACC); E(12.6, 17.6, 15.4, 21.4, (255, 255, 255))
        R(13.4, 6, 14.6, 17, ACC)
        for y in (6, 9, 12): R(17, y, 20, y + 1.2)
    elif kind == "chip":  # nvidia / tech
        R(8, 8, 20, 20, ACC); R(11.5, 11.5, 16.5, 16.5, TINT)
        for x in (10, 13, 16):
            R(x, 4.5, x + 1.6, 8); R(x, 20, x + 1.6, 23.5); R(4.5, x, 8, x + 1.6); R(20, x, 23.5, x + 1.6)
    elif kind == "dove":  # peace / ukraine
        P([(6, 17), (13, 10), (21, 8), (16, 14), (20, 15), (13, 19), (8, 20)], INK)
        P([(13, 12), (17, 5), (20, 6), (16, 12)], ACC)
        E(19.4, 7.4, 21, 9, ACC)
        L([(8, 20), (5, 23)], INK, 1.8); L([(11, 20), (9, 23.5)], INK, 1.8)
    elif kind == "hat":  # buffett / oracle
        R(9, 5, 19, 17); R(4, 17, 24, 19.4); R(9, 14.4, 19, 17, ACC)
    else:  # generic dot
        E(9, 9, 19, 19, ACC)
    return _done(im)

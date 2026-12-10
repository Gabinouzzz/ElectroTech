"""Génère les folios SVG de l'exercice 03 (deux moteurs en cascade, commande 24 V CC).

Usage : python3 generer_schema.py  -> écrit folio1_puissance.svg, folio2_commande.svg, schema.html
Symboles inspirés de la NF EN 60617, repérage selon le cours 03 (lettres repères, bornes 13-14 / 11-12 / 95-96, A1-A2).
"""
from pathlib import Path

W, H = 1500, 1000
X0, COLW, NCOL = 20, 146, 10
OUT = Path(__file__).parent


def col(x):
    return int((x - X0) // COLW) + 1


class Svg:
    def __init__(self):
        self.e = []

    def add(self, t):
        self.e.append(t)

    def line(self, x1, y1, x2, y2, w=2, dash=None, color="#000"):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}"{d}/>')

    def poly(self, pts, w=2, fill="none", dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        p = " ".join(f"{x},{y}" for x, y in pts)
        self.add(f'<polyline points="{p}" fill="{fill}" stroke="#000" stroke-width="{w}"{d}/>')

    def path(self, d, w=2, fill="none"):
        self.add(f'<path d="{d}" fill="{fill}" stroke="#000" stroke-width="{w}"/>')

    def rect(self, x, y, w, h, sw=2, fill="#fff", dash=None, stroke="#000"):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def circle(self, x, y, r, fill="#fff", sw=2):
        self.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="#000" stroke-width="{sw}"/>')

    def dot(self, x, y):
        self.circle(x, y, 3.5, fill="#000", sw=1)

    def text(self, x, y, t, size=13, anchor="start", weight="normal", color="#000", style=""):
        t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        self.add(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" '
                 f'fill="{color}" font-family="Arial, Helvetica, sans-serif"{style}>{t}</text>')

    # ---------- cadre ----------
    def frame(self, folio, nfolios, titre, sous_titre):
        self.rect(10, 10, W - 20, H - 20, sw=2, fill="#fff")
        for i in range(NCOL):
            x = X0 + i * COLW
            self.rect(x, 14, COLW, 22, sw=1, fill="#f3f3f3")
            self.text(x + COLW / 2, 30, str(i + 1), 12, "middle")
        # cartouche
        y = 905
        self.rect(X0, y, NCOL * COLW, 75, sw=2, fill="#fff")
        self.line(X0 + 420, y, X0 + 420, y + 75, 1)
        self.line(X0 + 1100, y, X0 + 1100, y + 75, 1)
        self.line(X0 + 1300, y, X0 + 1300, y + 75, 1)
        self.text(X0 + 10, y + 22, "Exercice 03 — Deux moteurs en cascade", 13, weight="bold")
        self.text(X0 + 10, y + 42, "Skill electrotechnique-fr", 11)
        self.text(X0 + 10, y + 62, "Normes : NF C 15-100 · NF EN 60204-1 · NF EN 60617", 11)
        self.text(X0 + 440, y + 30, titre, 18, weight="bold")
        self.text(X0 + 440, y + 55, sous_titre, 12)
        self.text(X0 + 1120, y + 30, "Date : 10/12/2026", 12)
        self.text(X0 + 1120, y + 55, "Indice : A", 12)
        self.text(X0 + 1320, y + 32, "Folio", 12)
        self.text(X0 + 1320, y + 60, f"{folio} / {nfolios}", 20, weight="bold")

    def svg(self):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
                + "".join(self.e) + "</svg>")

    # ---------- symboles ----------
    def contact(self, x, y1, y2, kind="NO", ym=None, fixed=None, name=None, t1=None, t2=None,
                act=None, trips=(), name_dx=0):
        """Contact vertical. kind NO/NC. fixed: x (disjoncteur), d (contacteur), s (sectionneur), si (inter-sect.)."""
        if ym is None:
            ym = (y1 + y2) / 2
        ya, yb = ym - 14, ym + 14
        self.line(x, y1, x, ya)
        self.line(x, yb, x, y2)
        if kind == "NO":
            self.line(x, yb, x - 14, ya + 2)
        else:
            self.line(x, ya, x - 14, ya)
            self.line(x, yb, x - 17, ya - 4)
        if fixed == "x":
            self.line(x - 5, ya - 5, x + 5, ya + 5)
            self.line(x - 5, ya + 5, x + 5, ya - 5)
        elif fixed == "d":
            self.path(f"M {x} {ya} A 6 6 0 0 1 {x} {ya - 12}")
        elif fixed in ("s", "si"):
            self.line(x - 7, ya, x + 7, ya)
            if fixed == "si":
                self.circle(x, ya - 8, 3.5)
        if t1:
            self.text(x + 7, ya - 3, t1, 10)
        if t2:
            self.text(x + 7, yb + 12, t2, 10)
        nx = x - 24
        if act == "bp":
            self.line(x - 7, ym, x - 32, ym, 1.5, "4,3")
            self.poly([(x - 28, ym - 7), (x - 34, ym - 7), (x - 34, ym + 7), (x - 28, ym + 7)])
            nx = x - 42
        elif act == "au":
            self.line(x - 9, ym - 2, x - 30, ym - 2, 1.5, "4,3")
            self.line(x - 30, ym - 11, x - 30, ym + 7)
            self.path(f"M {x - 30} {ym - 11} A 9 9 0 0 0 {x - 30} {ym + 7}")
            nx = x - 46
        elif act == "th":
            self.line(x - 9, ym - 2, x - 30, ym - 2, 1.5, "4,3")
            self.rect(x - 50, ym - 10, 20, 16, sw=1.5)
            self.poly([(x - 47, ym + 2), (x - 43, ym + 2), (x - 43, ym - 5), (x - 37, ym - 5), (x - 37, ym + 2), (x - 33, ym + 2)], 1.5)
            nx = x - 56
        elif act == "aux":
            self.line(x - 7, ym, x - 26, ym, 1.5, "4,3")
            nx = x - 30
        elif act == "theta":
            self.line(x - 7, ym, x - 30, ym, 1.5, "4,3")
            self.rect(x - 48, ym - 9, 18, 18, sw=1.5)
            self.text(x - 39, ym + 5, "θ", 13, "middle")
            nx = x - 54
        y = yb + 8
        for tr in trips:  # déclencheurs sur le conducteur, sous le contact
            self.rect(x - 11, y, 22, 18, sw=1.5)
            if tr == "mag":
                self.text(x, y + 13, "I>", 10, "middle", "bold")
            else:
                self.poly([(x - 8, y + 13), (x - 4, y + 13), (x - 4, y + 5), (x + 4, y + 5), (x + 4, y + 13), (x + 8, y + 13)], 1.5)
            y += 22
        if name:
            self.text(nx + name_dx, ym + 5, name, 14, "end", "bold")
        return ym

    def poles(self, xs, y1, y2, ym, fixed, name, tags, trips=(), info=None):
        for i, x in enumerate(xs):
            self.contact(x, y1, y2, "NO", ym=ym, fixed=fixed, t1=tags[2 * i], t2=tags[2 * i + 1], trips=trips)
        self.line(xs[-1] - 7, ym + 1, xs[0] - 36, ym + 1, 1.5, "5,4")
        self.text(xs[0] - 40, ym + 6, name, 15, "end", "bold")
        if info:
            for k, t in enumerate(info):
                self.text(xs[0] - 40, ym + 22 + 14 * k, t, 10, "end")

    def coil(self, x, yc, name, refs=()):
        self.rect(x - 24, yc - 13, 48, 26, sw=2)
        self.text(x + 8, yc - 17, "A1", 10)
        self.text(x + 8, yc + 26, "A2", 10)
        self.text(x - 30, yc + 5, name, 14, "end", "bold")
        for k, r in enumerate(refs):
            self.text(x + 8, yc + 48 + 13 * k, r, 10)

    def lamp(self, x, yc, name, couleur, desc):
        self.circle(x, yc, 13)
        d = 9.2
        self.line(x - d, yc - d, x + d, yc + d)
        self.line(x - d, yc + d, x + d, yc - d)
        self.text(x - 20, yc + 5, name, 14, "end", "bold")
        self.text(x + 20, yc - 3, couleur, 10, style=' font-style="italic"')
        for k, t in enumerate(desc):
            self.text(x + 20, yc + 10 + 12 * k, t, 10)

    def borne(self, x, y, num):
        self.circle(x, y, 4)
        self.text(x + 7, y + 4, num, 10)

    def fuse(self, x, y1, y2, name, cal):
        ym = (y1 + y2) / 2
        self.line(x, y1, x, y2)
        self.rect(x - 7, ym - 16, 14, 32, sw=2, fill="#fff")
        self.line(x, ym - 16, x, ym + 16)
        self.text(x - 14, ym + 5, name, 14, "end", "bold")
        self.text(x + 12, ym + 4, cal, 10)

    def motor(self, xs, cy, name, info):
        cx = xs[1]
        self.circle(cx, cy, 36)
        self.text(cx, cy - 2, "M", 20, "middle", "bold")
        self.text(cx, cy + 18, "3~", 14, "middle")
        self.text(cx - 46, cy + 5, name, 15, "end", "bold")
        for k, t in enumerate(info):
            self.text(cx + 78, cy - 22 + 14 * k, t, 11)

    def renvoi(self, x, y, label, vers, down=True):
        self.line(x, y, x, y + 18)
        self.add(f'<polygon points="{x - 6},{y + 18} {x + 6},{y + 18} {x},{y + 28}" fill="#000"/>')
        self.text(x + 10, y + 16, f"{label}  ▸ {vers}", 11, weight="bold")


# ==================== FOLIO 1 : PUISSANCE ====================
def folio1():
    s = Svg()
    s.frame(1, 2, "Circuit de puissance", "3 × 400 V + N + PE · 50 Hz — départs M1, M2 et alimentation de la commande 24 V CC")
    xL1, xL2, xL3, xN, xPE = 100, 130, 160, 190, 230
    yb = {"L1": 230, "L2": 250, "L3": 270, "N": 290}
    # Arrivée
    s.text(xL1 - 10, 58, "Arrivée depuis TGBT : 3 × 400 V + N + PE", 12, weight="bold")
    for x, l in zip([xL1, xL2, xL3, xN, xPE], ["L1", "L2", "L3", "N", "PE"]):
        s.text(x, 78, l, 10, "middle")
    # Q0 interrupteur-sectionneur 4P
    for i, x in enumerate([xL1, xL2, xL3, xN]):
        s.contact(x, 85, yb[["L1", "L2", "L3", "N"][i]], "NO", ym=140, fixed="si", t1=str(2 * i + 1), t2=str(2 * i + 2))
    s.line(xN - 7, 141, xL1 - 32, 141, 1.5, "5,4")
    s.text(xL1 - 36, 146, "Q0", 15, "end", "bold")
    s.text(xPE + 12, 120, "Interrupteur-sectionneur 4P 63 A", 10)
    s.text(xPE + 12, 133, "cadenassable (consignation)", 10)
    # Barres
    xend = 1010
    for l, y in yb.items():
        s.line(xL1 if l == "L1" else {"L2": xL2, "L3": xL3, "N": xN}[l], y, xend, y)
        s.text(xend + 8, y + 4, l, 11, weight="bold")
    for x, l in [(xL1, "L1"), (xL2, "L2"), (xL3, "L3"), (xN, "N")]:
        s.dot(x, yb[l])
    # PE
    yPE = 875
    s.line(xPE, 85, xPE, yPE)
    s.line(xPE, yPE, 1060, yPE, 3)
    s.dot(xPE, yPE)
    s.text(xPE + 6, yPE - 6, "PE", 12, weight="bold")

    # ---- Départ M1 : 15 kW ----
    m1 = [360, 390, 420]
    for x, l in zip(m1, ["L1", "L2", "L3"]):
        s.dot(x, yb[l])
        s.line(x, yb[l], x, 310)
    for x in m1:
        s.contact(x, 310, 425, "NO", ym=345, fixed="x", t1=None, t2=None, trips=("mag",))
    for i, x in enumerate(m1):
        s.text(x + 7, 328, str(2 * i + 1), 10)
        s.text(x + 7, 425, str(2 * i + 2), 10)
    s.line(m1[-1] - 7, 346, m1[0] - 36, 346, 1.5, "5,4")
    s.text(m1[0] - 40, 351, "Q1", 15, "end", "bold")
    s.text(m1[0] - 40, 367, "Disj. magnétique", 10, "end")
    s.text(m1[0] - 40, 380, "(court-circuit) 32 A", 10, "end")
    s.text(m1[0] - 40, 393, f"13-14 ▸ 2.{col(330)}", 10, "end")
    s.text(m1[0] - 40, 406, f"97-98 ▸ 2.{col(1060)}", 10, "end")
    # KM1
    s.poles(m1, 425, 520, 470, "d", "KM1", ["1", "2", "3", "4", "5", "6"],
            info=["Contacteur AC-3 32 A", "bobine 24 V CC", f"A1-A2 ▸ 2.{col(330)}"])
    # F1 relais thermique
    for i, x in enumerate(m1):
        s.line(x, 520, x, 610)
        s.rect(x - 11, 553, 22, 22, sw=1.5)
        s.poly([(x - 8, 569), (x - 4, 569), (x - 4, 559), (x + 4, 559), (x + 4, 569), (x + 8, 569)], 1.5)
        s.text(x + 5, 538, str(2 * i + 1), 10)
        s.text(x + 5, 598, str(2 * i + 2), 10)
    s.rect(m1[0] - 20, 546, 100, 36, sw=1.2, fill="none", dash="6,4")
    s.text(m1[0] - 26, 566, "F1", 15, "end", "bold")
    s.text(m1[0] - 26, 582, "Relais thermique", 10, "end")
    s.text(m1[0] - 26, 595, "23-32 A, réglé à 28 A", 10, "end")
    s.text(m1[0] - 26, 608, f"95-96 ▸ 2.{col(330)} · 97-98 ▸ 2.{col(980)}", 10, "end")
    # X1 + moteur
    for x, n in zip(m1, ["1", "2", "3"]):
        s.borne(x, 625, n)
        s.line(x, 629, x, 700)
    s.text(m1[0] - 26, 629, "X1", 13, "end", "bold")
    s.motor(m1, 720, "M1", ["P = 15 kW · 400 V Δ", "In ≈ 28 A (à lire", "sur la plaque)", "Démarrage direct"])
    s.text(m1[0] - 10, 690, "U1", 9, "end")
    s.text(m1[1] + 4, 690, "V1", 9)
    s.text(m1[2] + 4, 690, "W1", 9)
    s.line(426, 730, 450, 730)
    s.line(450, 730, 450, yPE)
    s.dot(450, yPE)
    s.borne(450, 790, "PE")

    # ---- Départ M2 : moteur auto ----
    m2 = [660, 690, 720]
    for x, l in zip(m2, ["L1", "L2", "L3"]):
        s.dot(x, yb[l])
        s.line(x, yb[l], x, 310)
    for x in m2:
        s.contact(x, 310, 440, "NO", ym=345, fixed="x", trips=("th", "mag"))
    for i, x in enumerate(m2):
        s.text(x + 7, 328, str(2 * i + 1), 10)
        s.text(x + 7, 440, str(2 * i + 2), 10)
    s.line(m2[-1] - 7, 346, m2[0] - 36, 346, 1.5, "5,4")
    s.text(m2[0] - 40, 351, "Q2", 15, "end", "bold")
    s.text(m2[0] - 40, 367, "Disj. moteur", 10, "end")
    s.text(m2[0] - 40, 380, "magnéto-thermique", 10, "end")
    s.text(m2[0] - 40, 393, "6-10 A, réglé à 8,2 A", 10, "end")
    s.text(m2[0] - 40, 406, f"13-14 ▸ 2.{col(560)}", 10, "end")
    s.text(m2[0] - 40, 419, f"97-98 ▸ 2.{col(1200)}", 10, "end")
    s.poles(m2, 440, 560, 500, "d", "KM2", ["1", "2", "3", "4", "5", "6"],
            info=["Contacteur AC-3 9 A", "bobine 24 V CC", f"A1-A2 ▸ 2.{col(560)}"])
    for x, n in zip(m2, ["4", "5", "6"]):
        s.borne(x, 625, n)
        s.line(x, 560, x, 621)
        s.line(x, 629, x, 700)
    s.text(m2[0] - 26, 629, "X1", 13, "end", "bold")
    s.motor(m2, 720, "M2", ["P = 4 kW (hypothèse)", "400 V Δ · In ≈ 8,2 A", "Marche automatique", "si M1 en marche"])
    s.text(m2[0] - 10, 690, "U1", 9, "end")
    s.text(m2[1] + 4, 690, "V1", 9)
    s.text(m2[2] + 4, 690, "W1", 9)
    s.line(726, 730, 750, 730)
    s.line(750, 730, 750, yPE)
    s.dot(750, yPE)
    s.borne(750, 790, "PE")

    # ---- Alimentation commande 24 V CC ----
    xa, xb = 960, 990
    s.dot(xa, yb["L1"])
    s.dot(xb, yb["N"])
    s.line(xa, yb["L1"], xa, 320)
    s.line(xb, yb["N"], xb, 320)
    for x, t in [(xa, ("1", "2")), (xb, ("N", "N"))]:
        s.contact(x, 320, 440, "NO", ym=355, fixed="x", t1=t[0], trips=("th", "mag"))
        s.text(x + 7, 436, t[1], 10)
    s.line(xb - 7, 356, xa - 36, 356, 1.5, "5,4")
    s.text(xa - 40, 361, "Q3", 15, "end", "bold")
    s.text(xa - 40, 377, "Disj. 1P+N 2 A", 10, "end")
    s.text(xa - 40, 390, "courbe C", 10, "end")
    s.rect(925, 440, 100, 80, sw=2)
    s.line(925, 520, 1025, 440, 1.5)
    s.text(940, 465, "~", 20)
    s.text(1000, 512, "=", 20)
    s.text(1030, 452, "230 V~", 10)
    s.text(1030, 466, "/ 24 V=", 10)
    s.text(1030, 480, "2,5 A", 10)
    s.text(918, 485, "G1", 15, "end", "bold")
    s.text(918, 500, "Alim. à découpage", 10, "end")
    s.text(918, 513, "(TBTS / TBTP)", 10, "end")
    s.line(1025, 500, 1060, 500)
    s.line(1060, 500, 1060, yPE)
    s.dot(1060, yPE)
    s.text(1066, 495, "PE", 10)
    xp, xm = 950, 1005
    s.text(xp - 4, 535, "+", 12, "end", weight="bold")
    s.text(xm + 6, 535, "−", 12, weight="bold")
    s.line(xp, 520, xp, 570)
    s.fuse(xp, 570, 640, "F2", "2 A")
    s.line(xp, 640, xp, 760)
    s.line(xm, 520, xm, 760)
    # liaison 0 V - PE
    s.dot(xm, 690)
    s.line(xm, 690, 1060, 690)
    s.dot(1060, 690)
    s.borne(1032, 690, "")
    s.text(1068, 712, "Liaison 0 V – PE (borne", 9)
    s.text(1068, 723, "sectionnable) — NF EN 60204-1", 9)
    s.text(1068, 734, "§9.4.3", 9)
    s.renvoi(xp, 760, "+24 V", f"2.{col(60)}")
    s.renvoi(xm, 790, "0 V", f"2.{col(60)}")

    # ---- Notes ----
    nx, ny = 1100, 60
    s.rect(nx, ny, 365, 520, sw=1, fill="#fafafa")
    s.text(nx + 12, ny + 24, "Notes de calcul / hypothèses", 13, weight="bold")
    lignes = [
        "Réseau 3 × 400 V + N + PE, 50 Hz.",
        "M1 : 15 kW, 400/690 V → couplage Δ sur 400 V.",
        "  In ≈ P / (√3·U·η·cos φ) ≈ 28 A",
        "  (η ≈ 0,91 ; cos φ ≈ 0,85 : lire la plaque).",
        "  Q1 magnétique 32 A : court-circuit.",
        "  F1 thermique 23-32 A réglé à In : surcharge.",
        "  KM1 AC-3 ≥ 28 A (15 kW sous 400 V).",
        "M2 : puissance non donnée → 4 kW (hyp.),",
        "  In ≈ 8,2 A ; Q2 GV 6-10 A réglé à In ;",
        "  KM2 AC-3 9 A.",
        "Ir réglé sur le courant EN LIGNE du",
        "couplage utilisé (cours 02).",
        "Pouvoirs de coupure ≥ Icc au point",
        "d'installation (Icc à fournir).",
        "Sections : Iz ≥ Ir, mode de pose et",
        "chute de tension à vérifier (NF C 15-100).",
        "Commande 24 V CC par alimentation G1",
        "à sortie TBTS/TBTP ; 0 V relié au PE",
        "(détection des défauts à la masse).",
        "Protection différentielle : en amont,",
        "selon le SLT de l'installation (TGBT).",
        "Couleurs (EN 60204-1) : puissance noir,",
        "N bleu clair, PE vert/jaune, commande =",
        "bleu foncé, 0 V : voir notice / cahier des",
        "charges (blanc/bleu foncé rayé courant).",
        "Démarrage direct 15 kW : Id ≈ 4 à 8 In,",
        "à valider avec le réseau, sinon Y/Δ.",
    ]
    for k, t in enumerate(lignes):
        s.text(nx + 12, ny + 46 + 17 * k, t, 11)
    return s.svg()


# ==================== FOLIO 2 : COMMANDE ====================
def folio2():
    s = Svg()
    s.frame(2, 2, "Circuit de commande 24 V CC", "Marche/arrêt M1 avec auto-maintien · M2 en marche automatique asservie à M1 · signalisation")
    yP, y0 = 100, 840
    s.text(60, yP - 10, f"+24 V ◂ 1.{col(950)} (F2)", 12, weight="bold")
    s.text(60, y0 + 20, f"0 V ◂ 1.{col(1005)}", 12, weight="bold")
    s.line(60, yP, 1280, yP, 2.5)
    s.line(60, y0, 1280, y0, 2.5)

    # H0 présence tension
    x = 93
    s.dot(x, yP)
    s.line(x, yP, x, 747)
    s.lamp(x, 760, "H0", "blanc", ["Présence", "tension"])
    s.line(x, 773, x, y0)
    s.dot(x, y0)

    # S0 arrêt d'urgence
    xau, ysub = 200, 230
    s.dot(xau, yP)
    s.contact(xau, yP, ysub, "NC", fixed=None, name="S0", t1="11", t2="12", act="au")
    s.text(xau + 30, 150, "Arrêt d'urgence", 10)
    s.text(xau + 30, 162, "coup de poing", 10)
    s.text(xau + 30, 174, "à accrochage", 10)
    s.dot(xau, ysub)
    s.line(xau, ysub, 820, ysub)

    # Branche KM1
    x = 330
    s.dot(x, ysub)
    s.contact(x, ysub, 300, "NC", name="F1", t1="95", t2="96", act="th")
    s.contact(x, 300, 370, "NO", name="Q1", t1="13", t2="14", act="aux")
    s.contact(x, 370, 440, "NC", name="S1", t1="11", t2="12", act="bp")
    s.text(x - 46, 424, "Arrêt M1", 10, "end")
    s.dot(x, 450)
    s.line(x, 440, x, 450)
    s.line(x, 450, 410, 450)
    s.contact(x, 450, 530, "NO", name="S2", t1="13", t2="14", act="bp")
    s.text(x - 46, 510, "Marche M1", 10, "end")
    s.contact(410, 450, 530, "NO", name="KM1", t1="13", t2="14", name_dx=4)
    s.line(410, 530, x, 530)
    s.dot(x, 530)
    s.line(x, 530, x, 627)
    s.coil(x, 640, "KM1", [f"1-2 · 3-4 · 5-6 ▸ 1.{col(390)}", f"13-14 ▸ 2.{col(410)} (maintien)",
                           f"53-54 ▸ 2.{col(560)}", f"63-64 ▸ 2.{col(690)}", "21-22 : libre"])
    s.line(x, 653, x, y0)
    s.dot(x, y0)

    # Branche KM2
    x = 560
    s.dot(x, ysub)
    s.contact(x, ysub, 300, "NO", name="Q2", t1="13", t2="14", act="aux")
    s.contact(x, 300, 370, "NO", name="KM1", t1="53", t2="54")
    s.text(x - 30, 356, "M1 en marche", 10, "end")
    s.line(x, 370, x, 627)
    s.coil(x, 640, "KM2", [f"1-2 · 3-4 · 5-6 ▸ 1.{col(690)}", f"13-14 ▸ 2.{col(820)}"])
    s.line(x, 653, x, y0)
    s.dot(x, y0)

    # H1 marche M1, H2 marche M2
    for x, dev, t, h, desc in [(690, "KM1", ("63", "64"), "H1", ["Marche M1"]), (820, "KM2", ("13", "14"), "H2", ["Marche M2"])]:
        s.dot(x, ysub) if x != 820 else None
        s.contact(x, ysub, 300, "NO", name=dev, t1=t[0], t2=t[1])
        s.line(x, 300, x, 747)
        s.lamp(x, 760, h, "vert", desc)
        s.line(x, 773, x, y0)
        s.dot(x, y0)

    # H3 défaut M1 (F1 97-98 // Q1 97-98), pris avant l'AU
    x1, x2 = 980, 1060
    s.dot(x1, yP)
    s.line(x1, yP, x1, 160)
    s.dot(x1, 160)
    s.line(x1, 160, x2, 160)
    s.contact(x1, 160, 240, "NO", name="F1", t1="97", t2="98", act="th")
    s.contact(x2, 160, 240, "NO", name="Q1", t1="97", t2="98", act="aux", name_dx=4)
    s.line(x2, 240, x1, 240)
    s.dot(x1, 240)
    s.line(x1, 240, x1, 747)
    s.lamp(x1, 760, "H3", "rouge", ["Défaut M1"])
    s.line(x1, 773, x1, y0)
    s.dot(x1, y0)

    # H4 défaut M2
    x = 1200
    s.dot(x, yP)
    s.contact(x, yP, 240, "NO", ym=200, name="Q2", t1="97", t2="98", act="aux")
    s.line(x, 240, x, 747)
    s.lamp(x, 760, "H4", "rouge", ["Défaut M2"])
    s.line(x, 773, x, y0)
    s.dot(x, y0)

    # Légende
    lx, ly = 1295, 130
    s.rect(lx, ly, 172, 560, sw=1, fill="#fafafa")
    s.text(lx + 10, ly + 22, "Fonctionnement", 12, weight="bold")
    leg = [
        "S2 : KM1 colle, auto-",
        "maintien par 13-14.",
        "KM1 53-54 ferme :",
        "KM2 colle, M2 démarre",
        "automatiquement.",
        "S1, S0 (AU), F1 ou Q1",
        "ouvert : KM1 retombe,",
        "donc KM2 aussi.",
        "Défaut Q2 : seul M2",
        "s'arrête.",
        "Arrêt prioritaire :",
        "S1 en série avant",
        "S2 // KM1.",
        "",
        "BP / voyants",
        "(NF EN 60204-1)",
        "S2 marche : blanc",
        "S1 arrêt : noir",
        "S0 AU : rouge sur",
        "fond jaune",
        "H0 blanc : tension",
        "H1, H2 vert : marche",
        "H3, H4 rouge : défaut",
        "",
        "Défauts et H0 pris",
        "avant S0 : restent",
        "visibles pendant AU.",
    ]
    for k, t in enumerate(leg):
        w = "bold" if t in ("BP / voyants",) else "normal"
        s.text(lx + 10, ly + 42 + 18.5 * k, t, 11, weight=w)
    return s.svg()


f1, f2 = folio1(), folio2()
(OUT / "folio1_puissance.svg").write_text(f1, encoding="utf-8")
(OUT / "folio2_commande.svg").write_text(f2, encoding="utf-8")
html = f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><title>Exercice 03 — Deux moteurs en cascade</title>
<style>body{{font-family:Arial,sans-serif;margin:16px;background:#eee}} .folio{{background:#fff;margin:0 auto 24px;max-width:1500px;box-shadow:0 1px 4px #0003}} svg{{width:100%;height:auto;display:block}}</style>
</head><body>
<div class="folio">{f1}</div>
<div class="folio">{f2}</div>
</body></html>"""
(OUT / "schema.html").write_text(html, encoding="utf-8")
print("ok")

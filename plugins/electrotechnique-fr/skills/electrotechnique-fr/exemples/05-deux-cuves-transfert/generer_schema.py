"""Exercice 05 : deux cuves, trois moteurs, transfert d'eau entre les cuves.

Usage : python3 generer_schema.py
Écrit folio1..folio5 (SVG) et schema.html dans le dossier du script.
Conventions : references/conventions-schema.md (dossier type SEE : garde, liste, puissance,
commande, borniers ; renvois folio-colonne « 4-8 » ; borniers XP / XC / XB).
Symboles inspirés de la NF EN 60617.
"""
from pathlib import Path

W, H = 1800, 1000
X0, COLW, NCOL = 20, 146, 12
TW = NCOL * COLW
OUT = Path(__file__).parent
NF = 5  # nombre de folios
F_PUIS, F_CDE = 3, 4
PROJET = "Exercice 05 — Deux cuves, transfert d'eau"


def col(x):
    return int((x - X0) // COLW) + 1


def ref(folio, x):
    return f"{folio}-{col(x)}"


class Svg:
    def __init__(self):
        self.e = []

    def add(self, t):
        self.e.append(t)

    def line(self, x1, y1, x2, y2, w=2, dash=None, color="#000"):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}"{d}/>')

    def poly(self, pts, w=2, fill="none", dash=None, color="#000"):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        p = " ".join(f"{x},{y}" for x, y in pts)
        self.add(f'<polyline points="{p}" fill="{fill}" stroke="{color}" stroke-width="{w}"{d}/>')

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
    def frame(self, folio, titre, sous_titre, colonnes=True):
        self.rect(10, 10, W - 20, H - 20, sw=2)
        if colonnes:
            for i in range(NCOL):
                x = X0 + i * COLW
                self.rect(x, 14, COLW, 22, sw=1, fill="#f3f3f3")
                self.text(x + COLW / 2, 30, str(i + 1), 12, "middle")
        y = 905
        self.rect(X0, y, TW, 75, sw=2)
        for dx in (560, 1350, 1560):
            self.line(X0 + dx, y, X0 + dx, y + 75, 1)
        self.text(X0 + 10, y + 22, PROJET, 13, weight="bold")
        self.text(X0 + 10, y + 42, "Skill electrotechnique-fr · BTS Électrotechnique", 11)
        self.text(X0 + 10, y + 62, "NF C 15-100 · NF EN 60204-1 · NF EN 60617 · NF EN 60947", 11)
        self.text(X0 + 580, y + 30, titre, 18, weight="bold")
        self.text(X0 + 580, y + 55, sous_titre, 12)
        self.text(X0 + 1370, y + 25, "Date : 14/12/2026", 12)
        self.text(X0 + 1370, y + 45, "Indice : A (création)", 12)
        prev = f"{folio - 1}" if folio > 1 else "—"
        nxt = f"{folio + 1}" if folio < NF else "—"
        self.text(X0 + 1370, y + 65, f"Folio préc. : {prev} · suiv. : {nxt}", 11)
        self.text(X0 + 1580, y + 30, "Folio", 12)
        self.text(X0 + 1580, y + 62, f"{folio} / {NF}", 22, weight="bold")

    def svg(self):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
                + "".join(self.e) + "</svg>")

    # ---------- symboles ----------
    def contact(self, x, y1, y2, kind="NO", ym=None, fixed=None, name=None, t1=None, t2=None,
                act=None, trips=(), desc=(), name_dx=0):
        """Contact vertical. kind NO/NC. fixed : x (disjoncteur), d (contacteur), si (inter-sectionneur)."""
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
        elif fixed == "si":
            self.line(x - 7, ya, x + 7, ya)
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
        elif act == "aux":
            self.line(x - 7, ym, x - 26, ym, 1.5, "4,3")
            nx = x - 30
        elif act == "flot":  # flotteur (interrupteur de niveau)
            self.line(x - 8, ym, x - 26, ym, 1.5, "4,3")
            self.circle(x - 33, ym, 7, sw=1.5)
            self.line(x - 44, ym + 10, x - 22, ym + 10, 1.2)
            self.path(f"M {x - 44} {ym + 13} q 3.5 -3 7 0 t 7 0 t 7 0", 1)
            nx = x - 48
        y = yb + 8
        for tr in trips:
            self.rect(x - 11, y, 22, 18, sw=1.5)
            if tr == "mag":
                self.text(x, y + 13, "I>", 10, "middle", "bold")
            else:
                self.poly([(x - 8, y + 13), (x - 4, y + 13), (x - 4, y + 5), (x + 4, y + 5), (x + 4, y + 13), (x + 8, y + 13)], 1.5)
            y += 22
        if name:
            self.text(nx + name_dx, ym + 5, name, 14, "end", "bold")
        for k, t in enumerate(desc):
            self.text(nx + name_dx, ym + 19 + 12 * k, t, 10, "end")
        return ym

    def poles(self, xs, y1, y2, ym, fixed, name, tags, trips=(), info=()):
        for i, x in enumerate(xs):
            self.contact(x, y1, y2, "NO", ym=ym, fixed=fixed, t1=tags[2 * i], t2=tags[2 * i + 1], trips=trips)
        self.line(xs[-1] - 7, ym + 1, xs[0] - 36, ym + 1, 1.5, "5,4")
        self.text(xs[0] - 40, ym + 6, name, 15, "end", "bold")
        for k, t in enumerate(info):
            self.text(xs[0] - 40, ym + 22 + 13 * k, t, 10, "end")

    def coil(self, x, yc, name, refs=(), desc=None):
        self.rect(x - 24, yc - 13, 48, 26, sw=2)
        self.text(x + 8, yc - 17, "A1", 10)
        self.text(x + 8, yc + 26, "A2", 10)
        self.text(x - 30, yc + 5, name, 14, "end", "bold")
        if desc:
            self.text(x - 30, yc + 19, desc, 10, "end")
        for k, r in enumerate(refs):
            self.text(x + 8, yc + 46 + 13 * k, r, 10)

    def lamp(self, x, yc, name, couleur, desc, below=False):
        self.circle(x, yc, 13)
        d = 9.2
        self.line(x - d, yc - d, x + d, yc + d)
        self.line(x - d, yc + d, x + d, yc - d)
        self.text(x - 20, yc + 5, name, 14, "end", "bold")
        if below:
            self.text(x + 18, yc - 3, couleur, 10, style=' font-style="italic"')
            for k, t in enumerate(desc):
                self.text(x + 8, yc + 38 + 12 * k, t, 10)
        else:
            self.text(x + 20, yc - 3, couleur, 10, style=' font-style="italic"')
            for k, t in enumerate(desc):
                self.text(x + 20, yc + 10 + 12 * k, t, 10)
        self.text(x + 7, yc - 16, "X1", 9)
        self.text(x + 7, yc + 24, "X2", 9)

    def borne(self, x, y, label, left=False):
        self.circle(x, y, 4.5, sw=1.5)
        if left:
            self.text(x - 8, y + 4, label, 10, "end")
        else:
            self.text(x + 8, y + 4, label, 10)

    def fuse(self, x, y1, y2, name, cal):
        ym = (y1 + y2) / 2
        self.line(x, y1, x, y2)
        self.rect(x - 7, ym - 16, 14, 32, sw=2)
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
            self.text(cx + 48, cy - 20 + 13 * k, t, 10.5)

    def fleche(self, x, y, label, down=True):
        self.line(x, y, x, y + 18)
        self.add(f'<polygon points="{x - 6},{y + 18} {x + 6},{y + 18} {x},{y + 28}" fill="#000"/>')
        self.text(x - 10, y + 16, label, 11, "end", weight="bold")

    def table(self, x, y, widths, rows, rh=22, head=True, size=11):
        tw = sum(widths)
        for r, row in enumerate(rows):
            yy = y + r * rh
            fill = "#e8eef7" if head and r == 0 else "#fff"
            self.rect(x, yy, tw, rh, sw=1, fill=fill)
            xx = x
            for c, (w, cell) in enumerate(zip(widths, row)):
                if c:
                    self.line(xx, yy, xx, yy + rh, 1)
                self.text(xx + 5, yy + rh - 7, str(cell), size, weight="bold" if head and r == 0 else "normal")
                xx += w
        return y + len(rows) * rh


# ==================== FOLIO 1 : PAGE DE GARDE + SYNOPTIQUE ====================
def folio1():
    s = Svg()
    s.frame(1, "Page de garde", "Dossier électrique : 2 cuves, 3 moteurs, transfert d'eau", colonnes=False)
    s.text(W / 2, 110, "DOSSIER DE SCHÉMAS ÉLECTRIQUES", 34, "middle", "bold")
    s.text(W / 2, 150, "Installation de transfert d'eau entre deux cuves", 22, "middle")
    s.text(W / 2, 178, "M1 : pompe cuve 1 → cuve 2 · M2 : pompe cuve 2 → cuve 1 · M3 : agitateur cuve 2", 15, "middle")

    # Synoptique
    def cuve(x, y, nom, bas, haut):
        s.poly([(x, y), (x, y + 300), (x + 260, y + 300), (x + 260, y)], 3)
        s.rect(x + 3, y + 120, 254, 177, sw=0, fill="#cfe3f7", stroke="#cfe3f7")
        s.text(x + 130, y - 12, nom, 16, "middle", "bold")
        # flotteurs
        for (yy, lab, txt) in [(y + 60, haut[0], haut[1]), (y + 250, bas[0], bas[1])]:
            s.line(x + 260, yy, x + 230, yy, 1.5)
            s.circle(x + 222, yy, 8, sw=1.5)
            s.text(x + 270, yy + 4, f"{lab} : {txt}", 12)
    cuve(260, 300, "CUVE 1", ("B1", "niveau bas"), ("B2", "niveau haut"))
    cuve(1060, 300, "CUVE 2", ("B3", "niveau bas"), ("B4", "niveau haut"))
    # pompes
    def pompe(cx, cy, nom, sens):
        s.circle(cx, cy, 26)
        s.text(cx, cy + 6, "P", 16, "middle", "bold")
        s.text(cx, cy + 48, nom, 13, "middle", "bold")
        s.text(cx, cy + 64, sens, 11, "middle")
    # M1 : aspiration bas cuve 1 -> refoulement haut cuve 2
    s.poly([(520, 570), (640, 570)], 3)
    pompe(666, 570, "M1", "cuve 1 → cuve 2")
    s.poly([(692, 570), (760, 570), (760, 330), (1090, 330), (1090, 360)], 3)
    s.add('<polygon points="1083,355 1097,355 1090,368" fill="#000"/>')
    # M2 : aspiration bas cuve 2 -> refoulement haut cuve 1
    s.poly([(1060, 520), (900, 520)], 3)
    pompe(874, 520, "M2", "cuve 2 → cuve 1")
    s.poly([(848, 520), (800, 520), (800, 260), (290, 260), (290, 360)], 3)
    s.add('<polygon points="283,355 297,355 290,368" fill="#000"/>')
    # agitateur M3
    s.circle(1190, 245, 24)
    s.text(1190, 251, "M3", 13, "middle", "bold")
    s.line(1190, 269, 1190, 540, 3)
    s.poly([(1160, 540), (1220, 520)], 4)
    s.poly([(1160, 520), (1220, 540)], 4)
    s.text(1222, 250, "agitateur", 12)
    s.text(1222, 264, "(cuve 2)", 12)

    # Hypothèses
    hx, hy = 80, 690
    s.text(hx, hy, "Hypothèses de l'exercice (à remplacer par les données réelles)", 14, weight="bold")
    hyp = [
        "Réseau 3 × 400 V + PE, 50 Hz, neutre non distribué ; SLT TT ; Icc au coffret ≤ 6 kA (à confirmer).",
        "M1, M2 : pompes centrifuges 4 kW, 400 V Δ, In ≈ 8,2 A. M3 : agitateur 1,5 kW, 400 V Δ, In ≈ 3,5 A. Démarrage direct.",
        "Commande 24 V CC (alimentation à découpage TBTS/TBTP), pupitre en porte d'armoire, flotteurs en contact sec.",
        "Transfert manuel par BP, arrêt automatique sur niveau : la cuve de départ ne doit pas être vide (marche à sec),",
        "la cuve d'arrivée ne doit pas être pleine (débordement). M1 et M2 ne tournent jamais ensemble (verrouillage).",
        "L'agitateur M3 n'est autorisé que si la cuve 2 n'est pas au niveau bas.",
    ]
    for k, t in enumerate(hyp):
        s.text(hx, hy + 24 + 20 * k, t, 13)
    return s.svg()


# ==================== FOLIO 2 : LISTE DES FOLIOS ====================
def folio2():
    s = Svg()
    s.frame(2, "Liste des folios", "Sommaire du dossier", colonnes=False)
    rows = [["Folio", "Désignation", "Contenu"],
            ["1", "Page de garde", "Synoptique des cuves, hypothèses"],
            ["2", "Liste des folios", "Sommaire"],
            ["3", "Circuit de puissance", "Arrivée 3 × 400 V + PE, Q0, départs M1, M2, M3, alimentation 24 V CC"],
            ["4", "Circuit de commande 24 V CC", "AU, transferts 1→2 et 2→1 verrouillés, agitateur, niveaux, signalisation"],
            ["5", "Borniers et nomenclature", "Borniers XP (puissance), XC (porte), XB (capteurs), liste du matériel"]]
    s.table(120, 120, [110, 420, 900], rows, rh=40, size=15)
    return s.svg()


# ==================== FOLIO 3 : PUISSANCE ====================
def folio3():
    s = Svg()
    s.frame(F_PUIS, "Circuit de puissance", "3 × 400 V + PE · 50 Hz — départs M1, M2, M3 et alimentation de la commande 24 V CC")
    xL = [100, 130, 160]
    xPE = 205
    yb = [230, 250, 270]
    yPE = 875
    # Arrivée + bornier XP
    s.text(60, 56, "Arrivée depuis TGBT (disj. 25 A + DDR 300 mA type S en amont)", 12, weight="bold")
    for x, l, n in zip(xL + [xPE], ["L1", "L2", "L3", "PE"], ["13", "14", "15", "16"]):
        s.text(x, 74, l, 10, "middle")
        s.line(x, 78, x, 95)
        s.borne(x, 90, f"XP{n}" if x == xPE else "", left=False)
    s.text(xL[0] - 10, 94, "XP13-15", 9, "end")
    for i, x in enumerate(xL):
        s.contact(x, 95, yb[i], "NO", ym=150, fixed="si", t1=str(2 * i + 1), t2=str(2 * i + 2))
    s.line(xL[-1] - 7, 151, xL[0] - 32, 151, 1.5, "5,4")
    s.text(xL[0] - 36, 156, "Q0", 15, "end", "bold")
    s.text(xPE + 12, 140, "Interrupteur-sectionneur", 10)
    s.text(xPE + 12, 153, "général 3P 32 A, cadenassable", 10)
    s.text(xPE + 12, 166, "(consignation)", 10)
    xend = 1230
    for i, (x, y) in enumerate(zip(xL, yb)):
        s.dot(x, y)
        s.line(x, y, xend, y)
        s.add(f'<polygon points="{xend},{y - 4} {xend},{y + 4} {xend + 9},{y}" fill="#000"/>')
        s.text(xend + 12, y + 4, f"L{2 * i + 2}", 11, weight="bold")
    s.text(xend - 20, yb[0] - 10, "n° de fil = borne aval de Q0", 9, "end")
    s.line(xPE, 95, xPE, yPE, 2, "8,4")
    s.line(xPE, yPE, 1235, yPE, 3, "8,4")
    s.dot(xPE, yPE)
    s.text(xPE + 6, yPE - 6, "PE", 12, weight="bold")

    departs = [
        dict(xs=[350, 380, 410], q="Q1", km="KM1", m="M1", xp=("1", "2", "3"), pe="XP10",
             q_info=["Disj. moteur", "magnéto-thermique", "6-10 A, réglé à 8,2 A", f"13-14 ▸ {ref(F_CDE, 300)}", f"97-98 ▸ {ref(F_CDE, 1250)}"],
             km_info=["Contacteur AC-3 9 A", "bobine 24 V CC", f"A1-A2 ▸ {ref(F_CDE, 300)}"],
             m_info=["Pompe cuve 1 → 2", "4 kW · 400 V Δ", "In ≈ 8,2 A", "≈ 2 900 tr/min"]),
        dict(xs=[640, 670, 700], q="Q2", km="KM2", m="M2", xp=("4", "5", "6"), pe="XP11",
             q_info=["Disj. moteur", "magnéto-thermique", "6-10 A, réglé à 8,2 A", f"13-14 ▸ {ref(F_CDE, 540)}", f"97-98 ▸ {ref(F_CDE, 1330)}"],
             km_info=["Contacteur AC-3 9 A", "bobine 24 V CC", f"A1-A2 ▸ {ref(F_CDE, 540)}"],
             m_info=["Pompe cuve 2 → 1", "4 kW · 400 V Δ", "In ≈ 8,2 A", "≈ 2 900 tr/min"]),
        dict(xs=[930, 960, 990], q="Q3", km="KM3", m="M3", xp=("7", "8", "9"), pe="XP12",
             q_info=["Disj. moteur", "magnéto-thermique", "2,5-4 A, réglé à 3,5 A", f"13-14 ▸ {ref(F_CDE, 780)}", f"97-98 ▸ {ref(F_CDE, 1410)}"],
             km_info=["Contacteur AC-3 9 A", "bobine 24 V CC", f"A1-A2 ▸ {ref(F_CDE, 780)}"],
             m_info=["Agitateur cuve 2", "1,5 kW · 400 V Δ", "In ≈ 3,5 A", "≈ 1 450 tr/min"]),
    ]
    for d in departs:
        xs = d["xs"]
        for x, y in zip(xs, yb):
            s.dot(x, y)
            s.line(x, y, x, 310)
        for i, x in enumerate(xs):
            s.contact(x, 310, 440, "NO", ym=345, fixed="x", trips=("th", "mag"))
            s.text(x + 7, 328, str(2 * i + 1), 10)
            s.text(x + 7, 438, str(2 * i + 2), 10)
        s.line(xs[-1] - 7, 346, xs[0] - 36, 346, 1.5, "5,4")
        s.text(xs[0] - 40, 351, d["q"], 15, "end", "bold")
        for k, t in enumerate(d["q_info"]):
            s.text(xs[0] - 40, 367 + 13 * k, t, 10, "end")
        s.poles(xs, 440, 570, 510, "d", d["km"], ["1", "2", "3", "4", "5", "6"], info=d["km_info"])
        for x, n in zip(xs, d["xp"]):
            s.line(x, 570, x, 700)
            s.borne(x, 625, n)
        s.text(xs[0] - 12, 629, "XP", 11, "end", "bold")
        for x, u in zip(xs, ["U1", "V1", "W1"]):
            s.text(x + 5, 692, u, 9)
        s.motor(xs, 730, d["m"], d["m_info"])
        xg = xs[0] - 30
        s.line(xs[1] - 36, 745, xg, 745)
        s.line(xg, 745, xg, yPE)
        s.borne(xg, 800, d["pe"], left=True)
        s.dot(xg, yPE)
        # fils intermédiaires
        s.text(xs[2] + 8, 300, "L2 L4 L6", 9)

    # Alimentation de la commande sur L1-L2 (pas de neutre)
    xa, xb = 1110, 1140
    s.dot(xa, yb[0])
    s.dot(xb, yb[1])
    s.line(xa, yb[0], xa, 320)
    s.line(xb, yb[1], xb, 320)
    for i, x in enumerate([xa, xb]):
        s.contact(x, 320, 440, "NO", ym=355, fixed="x", t1=str(2 * i + 1), trips=("th", "mag"))
        s.text(x + 7, 436, str(2 * i + 2), 10)
    s.line(xb - 7, 356, xa - 36, 356, 1.5, "5,4")
    s.text(xa - 40, 361, "Q4", 15, "end", "bold")
    s.text(xa - 40, 377, "Disj. 2P 2 A", 10, "end")
    s.text(xa - 40, 390, "courbe C", 10, "end")
    s.rect(1075, 440, 100, 80, sw=2)
    s.line(1075, 520, 1175, 440, 1.5)
    s.text(1090, 465, "~", 20)
    s.text(1150, 512, "=", 20)
    s.text(1180, 452, "Alim. 400 V~", 10)
    s.text(1180, 466, "/ 24 V=", 10)
    s.text(1180, 480, "5 A", 10)
    s.text(1068, 485, "G1", 15, "end", "bold")
    s.text(1180, 494, "découpage", 10)
    s.text(1180, 507, "TBTS/TBTP", 10)
    s.line(1175, 515, 1215, 515)
    s.line(1215, 515, 1215, yPE)
    s.dot(1215, yPE)
    s.text(1221, 535, "PE", 10)
    xp, xm = 1100, 1155
    s.text(xp - 4, 536, "+", 12, "end", weight="bold")
    s.text(xm + 6, 536, "−", 12, weight="bold")
    s.line(xp, 520, xp, 570)
    s.fuse(xp, 570, 640, "F1", "4 A")
    s.line(xp, 640, xp, 760)
    s.line(xm, 520, xm, 790)
    s.dot(xm, 690)
    s.line(xm, 690, 1215, 690)
    s.dot(1215, 690)
    s.borne(1185, 690, "")
    s.text(1162, 712, "0 V–PE sectionnable", 9)
    s.text(1162, 723, "EN 60204-1 §9.4.3", 9)
    s.fleche(xp, 760, f"fil 4 (+24 V) ▸ {ref(F_CDE, 60)}")
    s.fleche(xm, 790, f"fil 2 (0 V) ▸ {ref(F_CDE, 60)}")

    # Notes de calcul
    nx, ny = 1280, 56
    s.rect(nx, ny, 485, 800, sw=1, fill="#fafafa")
    s.text(nx + 12, ny + 24, "Notes de calcul (hypothèses du folio 1)", 13, weight="bold")
    lignes = [
        "Ib = P / (√3 · U · η · cos φ)",
        "M1, M2 (4 kW, η ≈ 0,86, cos φ ≈ 0,82) :",
        "  Ib ≈ 4000 / (1,732 × 400 × 0,86 × 0,82) ≈ 8,2 A",
        "M3 (1,5 kW, η ≈ 0,80, cos φ ≈ 0,78) : Ib ≈ 3,5 A",
        "→ lire In sur la plaque et régler Ir = In (couplage Δ).",
        "",
        "Bilan : M1 et M2 jamais ensemble (verrouillage)",
        "  Ib total ≈ 8,2 + 3,5 + 0,3 (commande) ≈ 12 A",
        "  → Q0 32 A ; protection amont 16 ou 20 A possible,",
        "     25 A retenu pour une extension (à justifier).",
        "",
        "Contacteurs : AC-3 (démarrage direct, coupure",
        "moteur lancé). 9 A ≥ 8,2 A.",
        "Disjoncteurs moteurs : classe 10 (pompes,",
        "démarrage < 10 s). PdC ≥ Icc au coffret.",
        "",
        "Câbles (cuivre, PVC, à vérifier selon pose) :",
        "  M1, M2 : 4G1,5 mm² (Iz > 8,2 A) ; M3 : 4G1,5 mm².",
        "  Chute de tension ≤ 5 % (autres usages)",
        "  depuis l'origine de l'installation.",
        "",
        "Commande : G1 alimenté entre L1 et L2 (pas de",
        "neutre). Puissance = Σ bobines (3 × ≈ 3 W) +",
        "voyants (5 × ≈ 1 W) + marge d'appel → 5 A",
        "(120 W) largement suffisant.",
        "0 V relié au PE : un défaut à la masse fait",
        "fondre F1 au lieu de provoquer une marche.",
        "",
        "Protection des personnes (TT) : DDR 300 mA en",
        "amont + masses reliées au PE (XP10-XP12).",
        "RA ≤ 50 V / 0,3 A ≈ 166 Ω.",
        "Les moteurs installés à l'extérieur ou près de",
        "l'eau : vérifier les influences externes (AD)",
        "et l'indice IP (IP55 mini recommandé).",
        "",
        "Couleurs (EN 60204-1) : puissance noir, PE",
        "vert/jaune, commande = bleu foncé.",
    ]
    for k, t in enumerate(lignes):
        s.text(nx + 12, ny + 46 + 19.6 * k, t, 11)
    return s.svg()


# ==================== FOLIO 4 : COMMANDE ====================
def folio4():
    s = Svg()
    s.frame(F_CDE, "Circuit de commande 24 V CC",
            "Transferts 1→2 / 2→1 verrouillés, arrêt sur niveau · agitateur M3 · signalisation")
    yP, y0 = 100, 850
    s.text(60, yP - 10, f"fil 4 (+24 V) ◂ {ref(F_PUIS, 1100)} (F1)", 12, weight="bold")
    s.text(60, y0 + 22, f"fil 2 (0 V) ◂ {ref(F_PUIS, 1155)}", 12, weight="bold")
    s.line(60, yP, 1420, yP, 2.5)
    s.line(60, y0, 1420, y0, 2.5)

    # H0 présence tension
    x = 85
    s.dot(x, yP)
    s.line(x, yP, x, 747)
    s.borne(x, 715, "XC13")
    s.lamp(x, 760, "H0", "blanc", ["Présence", "tension"])
    s.line(x, 773, x, y0)
    s.borne(x, 815, "XC20")
    s.dot(x, y0)

    # S0 arrêt d'urgence
    xau, ysub = 190, 205
    s.dot(xau, yP)
    s.line(xau, yP, xau, 118)
    s.borne(xau, 118, "XC1", left=True)
    s.contact(xau, 118, 188, "NC", name="S0", t1="11", t2="12", act="au")
    s.borne(xau, 192, "XC2", left=True)
    s.line(xau, 188, xau, ysub)
    s.text(xau + 40, 140, "Arrêt d'urgence", 10)
    s.text(xau + 40, 152, "coup de poing à accrochage", 10)
    s.text(xau + 40, 164, "(catégorie 0)", 10)
    s.dot(xau, ysub)
    s.line(xau, ysub, 1160, ysub)

    # S1 arrêt des transferts (commun)
    xs1 = 300
    s.dot(xs1, ysub)
    s.borne(xs1, 220, "XC3", left=True)
    s.contact(xs1, ysub, 280, "NC", ym=246, name="S1", t1="11", t2="12", act="bp", desc=["Arrêt transferts"])
    s.borne(xs1, 274, "XC4", left=True)
    s.line(xs1, 280, xs1, 290)
    s.dot(xs1, 290)
    s.line(xs1, 290, 540, 290)

    def branche_transfert(x, xm, q, s_m, km, km_v, b_dep, b_arr, lab_m, lab_dep, lab_arr, xc, xb, refs):
        s.contact(x, 290, 350, "NO", name=q, t1="13", t2="14", act="aux", desc=["disj. fermé"])
        s.dot(x, 360)
        s.line(x, 350, x, 360)
        s.line(x, 360, xm, 360)
        s.borne(x, 372, f"XC{xc[0]}", left=True)
        s.contact(x, 360, 440, "NO", ym=402, name=s_m, t1="13", t2="14", act="bp", desc=[lab_m])
        s.borne(x, 434, f"XC{xc[1]}", left=True)
        s.contact(xm, 360, 440, "NO", ym=402, name=km, t1="13", t2="14", name_dx=6)
        s.text(xm + 8, 408, "maintien", 9)
        s.line(xm, 440, xm, 450)
        s.line(xm, 450, x, 450)
        s.line(x, 440, x, 450)
        s.dot(x, 450)
        s.borne(x, 462, f"XB{xb[0]}", left=True)
        s.contact(x, 450, 520, "NO", ym=490, name=b_dep[0], t1=b_dep[1], t2=b_dep[2], act="flot", desc=[lab_dep])
        s.contact(x, 520, 590, "NC", ym=560, name=b_arr[0], t1=b_arr[1], t2=b_arr[2], act="flot", desc=[lab_arr])
        s.borne(x, 598, f"XB{xb[1]}", left=True)
        s.contact(x, 605, 660, "NC", ym=632, name=km_v, t1="21", t2="22", desc=["verrouillage"])
        s.line(x, 660, x, 679)
        s.coil(x, 692, km, refs)
        s.line(x, 705, x, y0)
        s.dot(x, y0)

    branche_transfert(300, 380, "Q1", "S2", "KM1", "KM2", ("B1", "13", "14"), ("B4", "11", "12"),
                      "Marche 1→2", "C1 non vide", "C2 non pleine", (5, 6), (1, 2),
                      [f"1-2·3-4·5-6 ▸ {ref(F_PUIS, 380)}", f"13-14 ▸ {ref(F_CDE, 380)}",
                       f"21-22 ▸ {ref(F_CDE, 540)}", f"53-54 ▸ {ref(F_CDE, 980)}"])
    s.dot(540, 290)
    branche_transfert(540, 620, "Q2", "S3", "KM2", "KM1", ("B3", "13", "14"), ("B2", "11", "12"),
                      "Marche 2→1", "C2 non vide", "C1 non pleine", (7, 8), (3, 4),
                      [f"1-2·3-4·5-6 ▸ {ref(F_PUIS, 670)}", f"13-14 ▸ {ref(F_CDE, 620)}",
                       f"21-22 ▸ {ref(F_CDE, 300)}", f"53-54 ▸ {ref(F_CDE, 1070)}"])

    # Branche agitateur M3
    x, xm = 780, 860
    s.dot(x, ysub)
    s.contact(x, ysub, 270, "NO", ym=240, name="Q3", t1="13", t2="14", act="aux", desc=["disj. fermé"])
    s.borne(x, 280, "XC9", left=True)
    s.contact(x, 286, 350, "NC", ym=318, name="S4", t1="11", t2="12", act="bp", desc=["Arrêt agitateur"])
    s.line(x, 270, x, 286)
    s.borne(x, 352, "XC10", left=True)
    s.dot(x, 360)
    s.line(x, 350, x, 360)
    s.line(x, 360, xm, 360)
    s.borne(x, 372, "XC11", left=True)
    s.contact(x, 360, 440, "NO", ym=402, name="S5", t1="13", t2="14", act="bp", desc=["Marche agitateur"])
    s.borne(x, 434, "XC12", left=True)
    s.contact(xm, 360, 440, "NO", ym=402, name="KM3", t1="13", t2="14", name_dx=6)
    s.text(xm + 8, 408, "maintien", 9)
    s.line(xm, 440, xm, 450)
    s.line(xm, 450, x, 450)
    s.line(x, 440, x, 450)
    s.dot(x, 450)
    s.borne(x, 462, "XB5", left=True)
    s.contact(x, 450, 520, "NO", ym=490, name="B3", t1="23", t2="24", act="flot", desc=["C2 non vide"])
    s.borne(x, 528, "XB6", left=True)
    s.line(x, 520, x, 679)
    s.coil(x, 692, "KM3", [f"1-2·3-4·5-6 ▸ {ref(F_PUIS, 960)}", f"13-14 ▸ {ref(F_CDE, 860)}",
                           f"53-54 ▸ {ref(F_CDE, 1160)}"])
    s.line(x, 705, x, y0)
    s.dot(x, y0)

    # Voyants de marche
    for x, dev, h, desc, xc in [(980, "KM1", "H1", ["Transfert", "1 → 2"], "XC14"),
                                (1070, "KM2", "H2", ["Transfert", "2 → 1"], "XC15"),
                                (1160, "KM3", "H3", ["Agitateur", "en marche"], "XC16")]:
        if x != 1160:
            s.dot(x, ysub)
        s.contact(x, ysub, 280, "NO", ym=245, name=dev, t1="53", t2="54")
        s.line(x, 280, x, 747)
        s.borne(x, 715, xc)
        s.lamp(x, 760, h, "vert", desc, below=True)
        s.line(x, 773, x, y0)
        s.borne(x, 832, "XC20")
        s.dot(x, y0)

    # Défaut commun (pris avant l'AU : reste visible)
    xs_d = [1250, 1330, 1410]
    s.dot(xs_d[0], yP)
    s.line(xs_d[0], yP, xs_d[0], 140)
    s.dot(xs_d[0], 140)
    s.line(xs_d[0], 140, xs_d[-1], 140)
    for x, q in zip(xs_d, ["Q1", "Q2", "Q3"]):
        if x != xs_d[0]:
            s.dot(x, 140)
        s.contact(x, 140, 220, "NO", name=q, t1="97", t2="98", act="aux", name_dx=4)
    s.line(xs_d[-1], 220, xs_d[0], 220)
    for x in xs_d[1:-1]:
        s.dot(x, 220)
    s.dot(xs_d[0], 220)
    s.line(xs_d[0], 220, xs_d[0], 747)
    s.borne(xs_d[0], 715, "XC17")
    s.lamp(xs_d[0], 760, "H4", "rouge", ["Défaut", "moteur"])
    s.line(xs_d[0], 773, xs_d[0], y0)
    s.borne(xs_d[0], 815, "XC20")
    s.dot(xs_d[0], y0)

    # Légende
    lx, ly = 1475, 60
    s.rect(lx, ly, 290, 830, sw=1, fill="#fafafa")
    s.text(lx + 10, ly + 22, "Fonctionnement", 12, weight="bold")
    leg = [
        "S2 (marche 1→2) : KM1 colle si",
        "Q1 fermé, C1 non vide (B1),",
        "C2 non pleine (B4) et KM2 au",
        "repos. Auto-maintien KM1 13-14.",
        "B4 s'ouvre (C2 pleine) ou B1",
        "(C1 vide) : KM1 retombe, le",
        "transfert s'arrête tout seul.",
        "S3 (marche 2→1) : idem avec",
        "KM2, B3 et B2.",
        "Verrouillage électrique KM1 21-22",
        "/ KM2 21-22 : jamais les deux",
        "pompes ensemble.",
        "S1 : arrêt des deux transferts.",
        "S5 / S4 : marche / arrêt",
        "agitateur, autorisé si C2 non",
        "vide (B3 23-24).",
        "S0 (AU) coupe toute la commande",
        "(arrêt de catégorie 0).",
        "Défaut Q1, Q2 ou Q3 : H4 allumé,",
        "le moteur concerné s'arrête",
        "(contact 13-14 du disjoncteur).",
        "",
        "Flotteurs (contacts secs)",
        "B1, B3 : fermés si niveau > bas",
        "B2, B4 : ouverts si niveau haut",
        "B3 : 2 contacts (13-14, 23-24)",
        "",
        "Couleurs (NF EN 60204-1)",
        "S2, S3, S5 marche : blanc",
        "S1, S4 arrêt : noir",
        "S0 AU : rouge sur fond jaune",
        "H0 blanc · H1-H3 vert · H4 rouge",
        "",
        "Bornier XC : porte d'armoire",
        "Bornier XB : capteurs terrain",
        "XC20 : retour 0 V des voyants",
        "H0 et H4 pris avant S0 : restent",
        "visibles pendant un AU.",
    ]
    for k, t in enumerate(leg):
        w = "bold" if t in ("Flotteurs (contacts secs)", "Couleurs (NF EN 60204-1)") else "normal"
        s.text(lx + 10, ly + 42 + 20.2 * k, t, 11, weight=w)
    return s.svg()


# ==================== FOLIO 5 : BORNIERS + NOMENCLATURE ====================
def folio5():
    s = Svg()
    s.frame(5, "Borniers et nomenclature", "Borniers XP (puissance), XC (porte), XB (capteurs) · liste du matériel", colonnes=False)
    s.text(40, 62, "Bornier -XP (puissance)", 14, weight="bold")
    xp = [["Borne", "Origine", "Destination", "Fil"],
          ["1-2-3", "KM1 2-4-6", "M1 U1-V1-W1", "4G1,5"],
          ["4-5-6", "KM2 2-4-6", "M2 U1-V1-W1", "4G1,5"],
          ["7-8-9", "KM3 2-4-6", "M3 U1-V1-W1", "4G1,5"],
          ["10 PE", "barre PE", "M1 masse", "V/J"],
          ["11 PE", "barre PE", "M2 masse", "V/J"],
          ["12 PE", "barre PE", "M3 masse", "V/J"],
          ["13-14-15", "TGBT L1-L2-L3", "Q0 1-3-5", "5G6"],
          ["16 PE", "TGBT PE", "barre PE", "V/J"]]
    s.table(40, 72, [90, 140, 150, 80], xp)

    s.text(540, 62, "Bornier -XC (porte d'armoire)", 14, weight="bold")
    xc = [["Borne", "Armoire", "Porte"],
          ["1 / 2", "fil 4 / ligne AU", "S0 11 / S0 12"],
          ["3 / 4", "ligne AU", "S1 11 / S1 12"],
          ["5 / 6", "Q1 14", "S2 13 / S2 14"],
          ["7 / 8", "Q2 14", "S3 13 / S3 14"],
          ["9 / 10", "Q3 14", "S4 11 / S4 12"],
          ["11 / 12", "S4 / KM3 13", "S5 13 / S5 14"],
          ["13", "fil 4", "H0 X1"],
          ["14 / 15 / 16", "KM1 / KM2 / KM3 54", "H1 / H2 / H3 X1"],
          ["17", "Q1-Q3 98", "H4 X1"],
          ["20", "fil 2 (0 V)", "H0…H4 X2 (shunt)"]]
    s.table(540, 72, [110, 180, 170], xc)

    s.text(1060, 62, "Bornier -XB (capteurs terrain, 24 V)", 14, weight="bold")
    xb = [["Borne", "Armoire", "Terrain"],
          ["1 / 2", "S2 // KM1 / KM2 21", "B1 13 → B4 12 (série)"],
          ["3 / 4", "S3 // KM2 / KM1 21", "B3 13 → B2 12 (série)"],
          ["5 / 6", "S5 // KM3 / KM3 A1", "B3 23 / B3 24"]]
    s.table(1060, 72, [90, 190, 200], xb)
    s.text(1060, 180, "Câble capteurs : multiconducteur blindé 0,75 mm², séparé des câbles de puissance.", 11)

    s.text(40, 360, "Nomenclature", 14, weight="bold")
    nom = [["Repère", "Désignation", "Caractéristiques", "Qté", "Justification"],
           ["Q0", "Interrupteur-sectionneur général", "3P 32 A, poignée cadenassable", "1", "Sectionnement / consignation (NF C 15-100, EN 60204-1)"],
           ["Q1, Q2", "Disjoncteur moteur magnéto-thermique", "6-10 A, classe 10, + aux. 13-14 / 97-98", "2", "Surcharge + court-circuit M1, M2 (Ir = 8,2 A)"],
           ["Q3", "Disjoncteur moteur magnéto-thermique", "2,5-4 A, classe 10, + aux. 13-14 / 97-98", "1", "Surcharge + court-circuit M3 (Ir = 3,5 A)"],
           ["Q4", "Disjoncteur 2P", "2 A courbe C", "1", "Protection primaire de G1"],
           ["KM1, KM2", "Contacteur", "AC-3 9 A, bobine 24 V CC, 1 NO + 1 NF + bloc 1 NO", "2", "Commande pompes, verrouillage par NF"],
           ["KM3", "Contacteur", "AC-3 9 A, bobine 24 V CC, 1 NO + bloc 1 NO", "1", "Commande agitateur"],
           ["G1", "Alimentation à découpage", "400 V~ / 24 V= 5 A, TBTS", "1", "Alimentation de la commande"],
           ["F1", "Fusible + porte-fusible", "4 A (sortie 24 V)", "1", "Protection secondaire (court-circuit 24 V)"],
           ["S0", "Arrêt d'urgence", "coup de poing rouge / fond jaune, 1 NF", "1", "NF EN 60204-1, ISO 13850"],
           ["S1, S4", "Bouton-poussoir arrêt", "noir, 1 NF", "2", "Arrêt transferts / arrêt agitateur"],
           ["S2, S3, S5", "Bouton-poussoir marche", "blanc, 1 NO", "3", "Marche 1→2, 2→1, agitateur"],
           ["H0", "Voyant", "blanc 24 V LED", "1", "Présence tension"],
           ["H1 à H3", "Voyant", "vert 24 V LED", "3", "Marche transferts et agitateur"],
           ["H4", "Voyant", "rouge 24 V LED", "1", "Défaut moteur (commun)"],
           ["B1 à B4", "Interrupteur à flotteur", "contact sec 24 V (B3 : 2 contacts)", "4", "Niveaux bas / haut des cuves"],
           ["M1, M2", "Moteur-pompe asynchrone", "4 kW 400 V Δ IP55", "2", "Transfert d'eau"],
           ["M3", "Moteur asynchrone agitateur", "1,5 kW 400 V Δ IP55", "1", "Brassage cuve 2"],
           ["XP, XC, XB", "Borniers", "à vis ou ressort + bornes PE", "-", "Raccordement"]]
    s.table(40, 370, [110, 290, 400, 50, 860], nom, rh=25)
    return s.svg()


if __name__ == "__main__":
    folios = [folio1(), folio2(), folio3(), folio4(), folio5()]
    noms = ["folio1_garde", "folio2_liste", "folio3_puissance", "folio4_commande", "folio5_borniers"]
    for n, f in zip(noms, folios):
        (OUT / f"{n}.svg").write_text(f, encoding="utf-8")
    body = "".join(f'<div class="folio">{f}</div>' for f in folios)
    html = f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><title>{PROJET}</title>
<style>body{{font-family:Arial,sans-serif;margin:16px;background:#eee}} .folio{{background:#fff;margin:0 auto 24px;max-width:1800px;box-shadow:0 1px 4px #0003}} svg{{width:100%;height:auto;display:block}}</style>
</head><body>{body}</body></html>"""
    (OUT / "schema.html").write_text(html, encoding="utf-8")
    print("ok")

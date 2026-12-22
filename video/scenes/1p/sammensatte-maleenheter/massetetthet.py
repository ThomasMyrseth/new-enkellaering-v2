"""Massetetthet · Matematikk 1P · Måleenheter og sammensatte enheter · Sammensatte måleenheter.

Content: server/knowledge_base/1p/maleenheter/sammensatte-maleenheter.md, rule «Massetetthet».
Exam task: Eksamen 1P vår 2026 (MAT1019, LK20), del 1, oppgave 8, Utdanningsdirektoratet, PDF page 15
(bokmål). The video shows the original text: a steel plate 1000 mm × 500 mm × 6 mm, steel 8 g/cm³.
The solutions are our own. Every number was checked with sympy: 54/20 = 2,7 (aluminium), ice 0,92 < 1;
1 L = 1000 cm³ of water = 1000 g = 1 kg; 5 · 5 · 2 = 50, 7,9 · 50 = 395; 200, 100, 50 mm = 20, 10, 5 cm,
20 · 10 · 5 = 1000, 7,9 · 1000 = 7900 g = 7,9 kg; the mistakes: 200 · 100 · 50 = 1 000 000 (mm³),
7,9 · 1 000 000 = 7 900 000 g = 7900 kg, 1 cm³ = 10 · 10 · 10 = 1000 mm³, 1 000 000 / 1000 = 1000 and the
wrong 1 000 000 / 10 = 100 000, 7,9 · 100 000 = 790 000 g = 790 kg; exam: 1000, 500, 6 mm = 100, 50, 0,6 cm,
100 · 50 = 5000, 5000 · 0,6 = 3000 cm³, 8 · 3000 = 24 000 g = 24 kg, and the check 3000 cm³ = 3 L of water
= 3 kg, 8 · 3 = 24 (also 1000 · 500 · 6 = 3 000 000 mm³ = 3000 cm³).

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 ./render.sh scenes/1p/sammensatte-maleenheter/massetetthet.py Massetetthet preview
With voice:            ./render.sh scenes/1p/sammensatte-maleenheter/massetetthet.py Massetetthet
Final:                 ./render.sh scenes/1p/sammensatte-maleenheter/massetetthet.py Massetetthet final
"""

import numpy as np
from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

RULE = r"\rho = \frac{m}{V}"
TOPIC_URL = "enkellaering.no/pensum/1p/maleenheter/sammensatte-maleenheter"
AGENDA = [
    "Hva er massetetthet?",
    "Finn massen",
    "Gjør om enhetene",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]
IRON = "#a8a29e"  # metal: iron and steel
WATER = "#f5f5f4"
SKEW = np.array([0.5, 0.32, 0.0])  # the depth direction of the oblique drawings


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def solid(w: float, h: float, d: float, shade=IRON, grid: tuple[int, int, int] | None = None) -> VGroup:
    """A box in oblique view: front face w × h, depth d drawn along SKEW. [0] front, [1] top, [2] side.

    grid = (nw, nh, nd) draws the unit cubes on the three faces.
    """
    o = SKEW * d
    p = [ORIGIN, RIGHT * w, RIGHT * w + UP * h, UP * h]
    shade = ManimColor(shade)
    front = Polygon(*p, fill_color=shade, fill_opacity=1)
    top = Polygon(p[3], p[2], p[2] + o, p[3] + o, fill_color=interpolate_color(shade, WHITE, 0.45), fill_opacity=1)
    side = Polygon(p[1], p[1] + o, p[2] + o, p[2], fill_color=interpolate_color(shade, BLACK, 0.12), fill_opacity=1)
    faces = VGroup(front, top, side).set_stroke(MUTED, 3)
    lines = VGroup()
    if grid:
        nw, nh, nd = grid
        for i in range(1, nw):
            x = RIGHT * w * i / nw
            lines.add(Line(p[0] + x, p[3] + x), Line(p[3] + x, p[3] + x + o))
        for j in range(1, nh):
            y = UP * h * j / nh
            lines.add(Line(p[0] + y, p[1] + y), Line(p[1] + y, p[1] + y + o))
        for k in range(1, nd):
            z = o * k / nd
            lines.add(Line(p[3] + z, p[2] + z), Line(p[1] + z, p[2] + z))
        lines.set_stroke(MUTED, 1.5)
    return VGroup(*faces, lines)


def dims(box: VGroup, w: str, h: str, d: str, font_size: int = 32) -> VGroup:
    """The three measures of a solid() box: under the front, left of the front, beside the depth edge."""
    fv, sv = box[0].get_vertices(), box[2].get_vertices()
    width = MathTex(w, font_size=font_size).next_to(Line(fv[0], fv[1]), DOWN, 0.2)
    height = MathTex(h, font_size=font_size).next_to(Line(fv[0], fv[3]), LEFT, 0.2)
    depth = MathTex(d, font_size=font_size).next_to((sv[0] + sv[1]) / 2, DR, 0.12)
    return VGroup(width, height, depth)


def scale(reading: str) -> VGroup:
    """A kitchen scale: [0] body, [1] pan, [2] screen, [3] reading."""
    body = RoundedRectangle(width=2.5, height=0.62, corner_radius=0.12, fill_color=LINE, fill_opacity=1,
                            stroke_color=AXIS, stroke_width=3)
    pan = RoundedRectangle(width=2.1, height=0.14, corner_radius=0.05, fill_color=AXIS, fill_opacity=1,
                           stroke_width=0).next_to(body, UP, 0)
    screen = RoundedRectangle(width=1.4, height=0.42, corner_radius=0.06, fill_color=FG, fill_opacity=1,
                              stroke_width=0).move_to(body)
    return VGroup(body, pan, screen, Text(reading, font_size=24, color=FILL).move_to(screen))


def cancel(m: Mobject) -> Line:
    return Line(m.get_corner(DL), m.get_corner(UR), color=ACCENT, stroke_width=4)


class Massetetthet(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.find_mass()
        self.convert()
        self.mistakes()
        self.exam_task()
        self.summary()
        self.chapters.save()

    # --- helpers ---------------------------------------------------------------------------

    def clear(self):
        if self.mobjects:
            self.play(*(FadeOut(m) for m in self.mobjects), run_time=0.6)

    def section(self, number: int) -> Mobject:
        """Start a chapter: record its time and show its heading."""
        self.chapters.start(AGENDA[number - 1], self.renderer.time)
        return self.heading(number)

    def heading(self, number: int) -> Mobject:
        """The heading alone, for a chapter's second screen."""
        h = Text(f"{number}  {AGENDA[number - 1]}", font_size=30, color=MUTED).to_corner(UL, buff=0.5)
        rule = Line(h.get_left(), h.get_left() + RIGHT * 2.2, color=ACCENT, stroke_width=4).next_to(h, DOWN, 0.12, LEFT)
        group = VGroup(h, rule)
        self.play(FadeIn(group, shift=RIGHT * 0.2), run_time=0.6)
        return group

    # --- intro: two cubes of 1 cm³ on two scales, then the agenda -----------------------------------

    def intro(self):
        scales, cubes, names, sizes = VGroup(), VGroup(), VGroup(), VGroup()
        for x, shade, name in ((-5.0, WATER, "vann"), (-2.0, IRON, "jern")):
            s = scale("0 g").move_to([x, -1.6, 0])
            c = solid(1.2, 1.2, 1.2, shade)
            c.next_to(s[1], UP, 0).set_x(x).shift(UP * 0.9)  # hovering, dropped onto the pan below
            scales.add(s)
            cubes.add(c)
            names.add(Text(name, font_size=30).next_to(s, DOWN, 0.25))
            sizes.add(MathTex(r"1\text{ cm}^3", font_size=32, color=MUTED).next_to(c, UP, 0.2))

        title = fit(Text("Massetetthet", font_size=76, weight=BOLD), 6.2)
        sub = Text("Matematikk 1P · Sammensatte måleenheter", font_size=26, color=MUTED)
        formula = MathTex(RULE, font_size=60)
        card = SurroundingRectangle(formula, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, formula)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        fit(right, 6.4)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(scales, cubes, names, sizes, right, brand)

        def drop(i: int, reading: str):
            new = Text(reading, font_size=24, color=FILL).move_to(scales[i][2])
            self.play(VGroup(cubes[i], sizes[i]).animate.shift(DOWN * 0.9), run_time=0.7, rate_func=rush_into)
            self.play(Transform(scales[i][3], new), Indicate(scales[i][2], color=ACCENT, scale_factor=1.1),
                      run_time=0.8)

        with self.voiceover(
            "Her er én kubikkcentimeter vann og én kubikkcentimeter jern. De er like store. "
            f"{mark('water')}Vannet veier ett gram. {mark('iron')}Jernet veier sju komma ni gram. Samme "
            f"størrelse, men nesten åtte ganger så tungt. {mark('rho')}Det er massetetthet: hvor mye én "
            "kubikkcentimeter av et stoff veier. Med den kan du regne ut hvor mye noe veier, helt uten vekt."
        ):
            self.wait_until_bookmark("water")
            drop(0, "1 g")
            self.wait_until_bookmark("iron")
            drop(1, "7,9 g")
            self.wait_until_bookmark("rho")
            self.play(Circumscribe(card, color=ACCENT, fade_out=True), run_time=1.5)

        # The agenda: times come from the previous render (see enkel/chapters.py).
        names_ = VGroup(*(Text(t, font_size=30) for t in AGENDA)).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        times = VGroup()
        for name, t in zip(names_, AGENDA):
            shown = self.chapters.shown(t)
            time = Text(shown or "–:––", font_size=30, color=ACCENT if shown else LINE).next_to(name, LEFT, 0.45)
            times.add(time.align_to(name[0], DOWN))  # on the baseline: each title starts with a capital
        head = Text("I denne videoen", font_size=28, color=MUTED)
        agenda = fit(VGroup(head, VGroup(times, names_)).arrange(DOWN, aligned_edge=LEFT, buff=0.5), 6.3)
        agenda.move_to(RIGHT * 3.5)
        rows = [VGroup(tm, nm) for tm, nm in zip(times, names_)]
        with self.voiceover(
            f"I denne videoen ser vi {mark('r1')}hva massetetthet er, {mark('r2')}og hvordan du finner massen når "
            f"du kjenner volumet. {mark('r3')}Så gjør vi om enheter, fra millimeter til centimeter og fra gram til "
            f"kilo. {mark('r4')}Vi ser på de vanligste feilene, {mark('r5')}løser en ekte eksamensoppgave "
            f"{mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(scales, cubes, names, sizes, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva er massetetthet ---------------------------------------------------------------------

    def what_it_is(self):
        self.section(1)
        f = MathTex(r"\rho", "=", r"\frac{m}{V}", font_size=120).move_to(UP * 0.9)
        rho_label = Text("massetetthet", font_size=30, color=ACCENT).next_to(f[0], LEFT, 0.5)
        m_label = Text("masse", font_size=30, color=ACCENT).next_to(f[2], RIGHT, 0.5).set_y(f[2][0].get_y())
        v_label = Text("volum", font_size=30, color=ACCENT).next_to(f[2], RIGHT, 0.5).set_y(f[2][2].get_y())
        unit = MathTex(r"\frac{\text{g}}{\text{cm}^3}", r"= \text{g/cm}^3", font_size=60)
        unit.move_to(DOWN * 1.75 + LEFT * 1.5)
        unit_words = Text("gram per kubikkcentimeter", font_size=28, color=ACCENT).next_to(unit, RIGHT, 0.5)
        with self.voiceover(
            f"{mark('f')}Massetetthet skrives med den greske bokstaven rho, og den er massen delt på volumet. "
            f"{mark('m')}m er massen, altså hvor mye noe veier. {mark('v')}V er volumet, hvor mye plass det tar. "
            f"{mark('unit')}Måler du massen i gram og volumet i kubikkcentimeter, blir enheten gram per "
            f"kubikkcentimeter. {mark('one')}Den sier hvor mange gram én kubikkcentimeter veier."
        ):
            self.wait_until_bookmark("f")
            self.play(Write(f), run_time=1.5)
            self.play(f[0].animate.set_color(ACCENT), FadeIn(rho_label, shift=RIGHT * 0.2), run_time=0.6)
            self.wait_until_bookmark("m")
            self.play(f[2][0].animate.set_color(ACCENT), FadeIn(m_label, shift=LEFT * 0.2), run_time=0.6)
            self.wait_until_bookmark("v")
            self.play(f[2][2].animate.set_color(ACCENT), FadeIn(v_label, shift=LEFT * 0.2), run_time=0.6)
            self.wait_until_bookmark("unit")
            self.play(Write(unit), run_time=1.5)
            self.wait_until_bookmark("one")
            self.play(FadeIn(unit_words, shift=LEFT * 0.2))
        self.clear()

        self.heading(1)
        task = MarkupText("En kloss veier 54 g og har volumet 20 cm<sup>3</sup>. Hva er massetettheten?",
                          font_size=30).to_edge(UP, buff=1.3)
        calc = MathTex(r"\rho = \frac{m}{V} = \frac{54}{20} = \;2{,}7\ \text{g/cm}^3", font_size=50)
        calc.move_to(LEFT * 3.2 + UP * 0.6)
        calc_box = SurroundingRectangle(calc[0][-8:], color=ACCENT, buff=0.12, corner_radius=0.06)
        data = (("is", "0,92"), ("vann", "1"), ("aluminium", "2,7"), ("jern", "7,9"), ("gull", "19,3"))
        table = VGroup(
            VGroup(Text("stoff", font_size=26, color=MUTED), MathTex(r"\text{g/cm}^3", font_size=32, color=MUTED)),
            *(VGroup(Text(s, font_size=30), Text(r, font_size=30)) for s, r in data),
        )
        for i, row in enumerate(table):
            y = 1.25 - 0.55 * i
            row[0].move_to([2.3, y, 0], aligned_edge=LEFT)
            row[1].move_to([5.6, y, 0], aligned_edge=RIGHT)
        rule_line = Line([2.2, 1.0, 0], [5.7, 1.0, 0], color=LINE, stroke_width=3)
        water = MathTex(r"1\text{ L vann} = 1000\text{ cm}^3 \;\longrightarrow\; 1000\text{ g} = 1\text{ kg}",
                        font_size=40, color=MUTED).to_edge(DOWN, buff=0.7)
        with self.voiceover(
            f"{mark('task')}Et eksempel: en kloss veier femtifire gram og har volumet tjue kubikkcentimeter. "
            f"{mark('calc')}Massetettheten er femtifire delt på tjue, altså to komma sju gram per kubikkcentimeter. "
            f"{mark('table')}Hvert stoff har sin egen massetetthet, og du finner den i tabeller. {mark('al')}To komma "
            "sju passer med aluminium, så klossen er nok av aluminium."
        ):
            self.wait_until_bookmark("task")
            self.play(FadeIn(task), run_time=1)
            self.wait_until_bookmark("calc")
            self.play(Write(calc), run_time=2)
            self.play(Create(calc_box))
            self.wait_until_bookmark("table")
            self.play(FadeIn(table[0]), Create(rule_line), LaggedStart(*(FadeIn(r) for r in table[1:]), lag_ratio=0.3),
                      run_time=1.6)
            self.wait_until_bookmark("al")
            self.play(table[3].animate.set_color(ACCENT), run_time=0.6)
        with self.voiceover(
            f"{mark('water')}Vann har massetetthet én: én kubikkcentimeter vann veier ett gram. {mark('ice')}Is har "
            f"null komma ni to. Det er mindre enn vann, og derfor flyter isen. {mark('litre')}Og siden en liter er "
            "tusen kubikkcentimeter, veier en liter vann tusen gram. Det er ett kilo."
        ):
            self.wait_until_bookmark("water")
            self.play(table[3].animate.set_color(FG), table[2].animate.set_color(ACCENT), run_time=0.6)
            self.wait_until_bookmark("ice")
            self.play(table[1].animate.set_color(ACCENT), run_time=0.6)
            self.wait_until_bookmark("litre")
            self.play(Write(water), run_time=2)
        self.clear()

    # --- 2 · finn massen --------------------------------------------------------------------------------

    def find_mass(self):
        self.section(2)
        f1 = MathTex(r"\rho = \frac{m}{V}", font_size=80).move_to(LEFT * 3.2 + UP * 0.6)
        arrow = Arrow(LEFT * 0.9, RIGHT * 0.9, color=AXIS, buff=0).move_to(UP * 0.6)
        why = Text("gang med V", font_size=26, color=MUTED).next_to(arrow, UP, 0.2)
        f2 = MathTex(r"m = \rho \cdot V", font_size=80).move_to(RIGHT * 3.2 + UP * 0.6)
        f2_box = SurroundingRectangle(f2, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        idea = MarkupText("Hver cm<sup>3</sup> veier <i>ρ</i> gram, og du har <i>V</i> av dem.", font_size=32,
                          color=MUTED).move_to(DOWN * 1.8)
        with self.voiceover(
            "Ofte vet du hva stoffet er, og du kjenner volumet. Da vil du finne massen. "
            f"{mark('flip')}Snu formelen: gang med V på begge sider, så får du at m er lik rho ganger V. "
            f"{mark('idea')}Det gir mening: hver kubikkcentimeter veier rho gram, og du har V kubikkcentimeter."
        ):
            self.play(Write(f1), run_time=1.2)
            self.wait_until_bookmark("flip")
            self.play(GrowArrow(arrow), FadeIn(why), run_time=0.8)
            self.play(TransformFromCopy(f1, f2), run_time=1.2)
            self.play(FadeIn(f2_box))
            self.wait_until_bookmark("idea")
            self.play(FadeIn(idea, shift=UP * 0.15))
        self.clear()

        self.heading(2)
        task = VGroup(
            Text("En jernkloss er 5 cm lang, 5 cm bred og 2 cm høy.", font_size=30),
            MarkupText("Jern har massetetthet 7,9 g/cm<sup>3</sup>. Hvor mye veier klossen?", font_size=30),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(UP, buff=1.3)
        box = solid(2.75, 1.1, 2.75, grid=(5, 2, 5)).move_to(LEFT * 3.6 + DOWN * 0.9)
        labels = dims(box, r"5\text{ cm}", r"2\text{ cm}", r"5\text{ cm}")
        steps = VGroup(
            MathTex(r"V = 5 \cdot 5 \cdot 2 = 50\ \text{cm}^3", font_size=46),
            MathTex(r"m = \rho \cdot V = 7{,}9 \cdot 50 = 395\ \text{g}", font_size=46),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(RIGHT * 2.6 + UP * 0.2)
        answer_box = SurroundingRectangle(steps[1][0][-4:], color=ACCENT, buff=0.12, corner_radius=0.06)
        units = MathTex(r"\frac{\text{g}}{\text{cm}^3}", r"\cdot", r"\text{cm}^3", "=", r"\text{g}", font_size=50)
        units.next_to(steps, DOWN, 0.7).align_to(steps, LEFT)
        cuts = VGroup(cancel(units[0][2:5]), cancel(units[2]))
        with self.voiceover(
            f"{mark('task')}Et eksempel: en jernkloss er fem centimeter lang, fem centimeter bred og to centimeter "
            "høy. Jern har massetetthet sju komma ni gram per kubikkcentimeter. Hvor mye veier klossen? "
            f"{mark('vol')}Først volumet: lengde ganger bredde ganger høyde. Fem ganger fem ganger to er femti "
            f"kubikkcentimeter. {mark('cubes')}Det er de femti små terningene i figuren. {mark('mass')}Hver av dem "
            "veier sju komma ni gram. Sju komma ni ganger femti er tre hundre og nittifem gram."
        ):
            self.wait_until_bookmark("task")
            self.play(FadeIn(task), FadeIn(box[:3]), FadeIn(labels), run_time=1.2)
            self.wait_until_bookmark("vol")
            self.play(Write(steps[0]), run_time=1.6)
            self.wait_until_bookmark("cubes")
            self.play(Create(box[3]), run_time=1.5)
            self.wait_until_bookmark("mass")
            self.play(Write(steps[1]), run_time=1.8)
            self.play(Create(answer_box))
        with self.voiceover(
            f"{mark('units')}Se på enhetene: gram per kubikkcentimeter ganger kubikkcentimeter. {mark('cut')}"
            "Kubikkcentimeterne forkorter hverandre, og du står igjen med gram. Det går bare når volumet er i "
            "kubikkcentimeter."
        ):
            self.wait_until_bookmark("units")
            self.play(Write(units[:3]), run_time=1.4)
            self.wait_until_bookmark("cut")
            self.play(Create(cuts), run_time=0.8)
            self.play(Write(units[3:]), run_time=0.8)
        self.clear()

    # --- 3 · gjør om enhetene -------------------------------------------------------------------------

    def convert(self):
        self.section(3)
        task = VGroup(
            Text("En jernkloss er 200 mm lang, 100 mm bred og 50 mm høy.", font_size=30),
            MarkupText("Jern har massetetthet 7,9 g/cm<sup>3</sup>. Hvor mye veier klossen?", font_size=30),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(UP, buff=1.3)
        box = solid(3.6, 0.9, 1.8).move_to(LEFT * 3.2 + DOWN * 1.0)
        mm = dims(box, r"200\text{ mm}", r"50\text{ mm}", r"100\text{ mm}")
        cm = dims(box, r"20\text{ cm}", r"5\text{ cm}", r"10\text{ cm}")
        for m in cm:
            m.set_color(ACCENT)

        # a ruler: one centimetre, ten millimetres
        length = 4.0
        ruler = VGroup(Line(ORIGIN, RIGHT * length, color=FG, stroke_width=4))
        for i in range(11):
            tall = 0.4 if i in (0, 10) else 0.28 if i == 5 else 0.18
            ruler.add(Line(RIGHT * length * i / 10, RIGHT * length * i / 10 + UP * tall, color=FG, stroke_width=3))
        ruler.move_to(RIGHT * 3.4 + UP * 0.55)
        one_cm = MathTex(r"1\text{ cm} = 10\text{ mm}", font_size=40).next_to(ruler, UP, 0.3)
        rule = Text("mm → cm: del på 10", font_size=30, color=ACCENT).next_to(ruler, DOWN, 0.35)
        conv = VGroup(
            MathTex(r"200\text{ mm} = 20\text{ cm}", font_size=40),
            MathTex(r"100\text{ mm} = 10\text{ cm}", font_size=40),
            MathTex(r"50\text{ mm} = 5\text{ cm}", font_size=40),
        ).arrange(DOWN, buff=0.25).next_to(rule, DOWN, 0.45)
        for row in conv:
            row.align_to(conv[0], RIGHT)  # the = signs in a column: every right side is «…0 cm» wide or narrower
        with self.voiceover(
            f"{mark('task')}Nå er målene i millimeter. En jernkloss er to hundre millimeter lang, hundre "
            "millimeter bred og femti millimeter høy. Massetettheten er fortsatt sju komma ni gram per "
            f"kubikkcentimeter. {mark('must')}Den er oppgitt per kubikkcentimeter, så volumet må også være i "
            f"kubikkcentimeter. Derfor gjør du om lengdene først. {mark('ruler')}En centimeter er ti millimeter. "
            f"{mark('rule')}Fra millimeter til centimeter deler du altså på ti."
        ):
            self.wait_until_bookmark("task")
            self.play(FadeIn(task), FadeIn(box), FadeIn(mm), run_time=1.2)
            self.wait_until_bookmark("must")
            self.play(Indicate(task[1], color=ACCENT, scale_factor=1.03), run_time=1.2)
            self.wait_until_bookmark("ruler")
            self.play(Create(ruler), FadeIn(one_cm), run_time=1.4)
            self.wait_until_bookmark("rule")
            self.play(FadeIn(rule, shift=UP * 0.15))
        with self.voiceover(
            f"{mark('c1')}To hundre millimeter er tjue centimeter, {mark('c2')}hundre millimeter er ti centimeter, "
            f"{mark('c3')}og femti millimeter er fem centimeter."
        ):
            for key, row, old, new in zip(("c1", "c2", "c3"), conv, (mm[0], mm[2], mm[1]), (cm[0], cm[2], cm[1])):
                self.wait_until_bookmark(key)
                self.play(Write(row), Transform(old, new), run_time=1.0)
        self.clear()

        self.heading(3)
        box = solid(3.6, 0.9, 1.8).move_to(LEFT * 3.2 + DOWN * 0.6)
        labels = dims(box, r"20\text{ cm}", r"5\text{ cm}", r"10\text{ cm}")
        steps = VGroup(
            MathTex(r"V = 20 \cdot 10 \cdot 5 = 1000\ \text{cm}^3", font_size=46),
            MathTex(r"m = 7{,}9 \cdot 1000 = 7900\ \text{g}", font_size=46),
            MathTex(r"7900\ \text{g} = 7{,}9\ \text{kg}", font_size=46),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(RIGHT * 2.9 + UP * 1.2)
        kg_note = Text("1 kg = 1000 g: del på 1000", font_size=26, color=MUTED).next_to(steps[2], DOWN, 0.3, LEFT)
        answer_box = SurroundingRectangle(steps[2], color=ACCENT, buff=0.15, corner_radius=0.06)
        litre = VGroup(
            MathTex(r"1000\text{ cm}^3 = 1\text{ L}", font_size=40, color=MUTED),
            Text("1 L jern veier 7,9 kg. 1 L vann veier 1 kg.", font_size=28, color=MUTED),
        ).arrange(DOWN, buff=0.25).to_edge(DOWN, buff=0.6)
        with self.voiceover(
            f"{mark('vol')}Volumet er tjue ganger ti ganger fem, som er tusen kubikkcentimeter. {mark('mass')}Massen "
            f"er sju komma ni ganger tusen, altså sju tusen ni hundre gram. {mark('kg')}Så mange gram er tungvint, så "
            "vi gjør om til kilo. Ett kilo er tusen gram, så du deler på tusen og får sju komma ni kilo."
        ):
            self.play(FadeIn(box), FadeIn(labels), run_time=0.8)
            self.wait_until_bookmark("vol")
            self.play(Write(steps[0]), run_time=1.6)
            self.wait_until_bookmark("mass")
            self.play(Write(steps[1]), run_time=1.6)
            self.wait_until_bookmark("kg")
            self.play(Write(steps[2]), FadeIn(kg_note), run_time=1.4)
            self.play(Create(answer_box))
        with self.voiceover(
            f"{mark('litre')}Tusen kubikkcentimeter er forresten én liter. En liter jern veier altså sju komma ni "
            "kilo, mens en liter vann bare veier ett."
        ):
            self.wait_until_bookmark("litre")
            self.play(FadeIn(litre, shift=UP * 0.15), run_time=1)
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        given = MarkupText("Jernklossen: 200 mm · 100 mm · 50 mm og 7,9 g/cm<sup>3</sup>", font_size=30,
                           color=MUTED).to_edge(UP, buff=1.3)
        wrong = VGroup(
            MathTex(r"V = 200 \cdot 100 \cdot 50 = 1\,000\,000", font_size=44, color=RED),
            MathTex(r"m = 7{,}9 \cdot 1\,000\,000 = 7\,900\,000\ \text{g} = 7900\ \text{kg}", font_size=44, color=RED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        tons = Text("nesten 8 tonn?", font_size=30, color=RED)
        why = MathTex(r"1\text{ cm}^3 = 10 \cdot 10 \cdot 10\text{ mm}^3 = 1000\text{ mm}^3", font_size=42, color=MUTED)
        right = MathTex(r"V = 20 \cdot 10 \cdot 5 = 1000\ \text{cm}^3 \qquad m = 7{,}9\ \text{kg}", font_size=44,
                        color=GREEN)
        VGroup(wrong, why, right).arrange(DOWN, buff=0.85).next_to(given, DOWN, 0.6)
        tons.next_to(wrong, DOWN, 0.12, RIGHT)
        with self.voiceover(
            f"Den vanligste feilen er å gange millimeterne rett inn. {mark('wrong')}To hundre ganger hundre ganger "
            "femti er én million. Ganger du med sju komma ni, får du sju komma ni millioner gram. "
            f"{mark('tons')}Det er nesten åtte tonn, for en kloss du kan løfte. {mark('why')}Volumet var i "
            "kubikkmillimeter, ikke kubikkcentimeter. En kubikkcentimeter er ti ganger ti ganger ti, altså tusen "
            f"kubikkmillimeter. Derfor ble svaret tusen ganger for stort. {mark('right')}Gjør om til centimeter "
            "først, så får du sju komma ni kilo."
        ):
            self.play(FadeIn(given))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong[0]), run_time=1.4)
            self.play(Write(wrong[1]), run_time=1.8)
            self.wait_until_bookmark("tons")
            self.play(FadeIn(tons), Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("why")
            self.play(Write(why), run_time=1.8)
            self.wait_until_bookmark("right")
            self.play(Write(right), run_time=1.6)
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
        self.clear()

        self.heading(4)
        wrong2 = VGroup(
            MathTex(r"1\,000\,000\text{ mm}^3 = 100\,000\text{ cm}^3", font_size=50, color=RED),
            Text("delt på 10", font_size=28, color=RED),
        ).arrange(RIGHT, buff=0.5)
        right2 = VGroup(
            MathTex(r"1\,000\,000\text{ mm}^3 = 1000\text{ cm}^3", font_size=50, color=GREEN),
            Text("delt på 1000", font_size=28, color=GREEN),
        ).arrange(RIGHT, buff=0.5)
        tip = Text("Tips: gjør om lengdene til cm før du ganger dem sammen.", font_size=30, color=MUTED)
        VGroup(wrong2, right2, tip).arrange(DOWN, buff=0.9).shift(DOWN * 0.2)
        right2.align_to(wrong2, LEFT)
        with self.voiceover(
            f"Den andre feilen kommer når du gjør om volumet etterpå. {mark('wrong')}Mange deler på ti, fordi en "
            "centimeter er ti millimeter. Da får du hundre tusen kubikkcentimeter, og klossen veier sju hundre og "
            f"nitti kilo. {mark('right')}For kubikk må du dele på tusen: én million kubikkmillimeter er tusen "
            f"kubikkcentimeter. {mark('tip')}Tipset er enkelt: gjør om lengdene til centimeter før du ganger dem "
            "sammen. Da slipper du å tenke på kubikk i det hele tatt."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong2), run_time=1.6)
            self.play(Create(Cross(wrong2[0], stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right2), run_time=1.6)
            self.play(Create(SurroundingRectangle(right2[0], color=GREEN, buff=0.15)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen 1P vår 2026 · Del 1 · Oppgave 8", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        task = VGroup(
            Text("En stålplate har form som et rektangel.", font_size=32),
            Text("Platen er 1000 mm lang, 500 mm bred og 6 mm tykk.", font_size=32),
            MarkupText("Stål har en massetetthet på 8 g/cm<sup>3</sup>", font_size=32),
            Text("Hvor mye veier stålplaten?", font_size=32),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        task[2].shift(DOWN * 0.3)
        task[3].shift(DOWN * 0.6)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.5)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra 1P våren 2026. Den er fra del 1, der du ikke har kalkulator. "
            f"{mark('task')}En stålplate har form som et rektangel. Platen er tusen millimeter lang, fem hundre "
            "millimeter bred og seks millimeter tykk. Stål har en massetetthet på åtte gram per kubikkcentimeter. "
            f"Hvor mye veier stålplaten? {mark('pause')}Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=3)
        self.wait(1)
        self.clear()

        self.heading(5)
        plate = solid(6.0, 0.22, 3.0).move_to(LEFT * 0.6 + UP * 0.9)  # thickness drawn larger than to scale
        mm = dims(plate, r"1000\text{ mm}", r"6\text{ mm}", r"500\text{ mm}")
        cm = dims(plate, r"100\text{ cm}", r"0{,}6\text{ cm}", r"50\text{ cm}")
        for m in cm:
            m.set_color(ACCENT)
        conv = VGroup(
            MathTex(r"1000\text{ mm} = 100\text{ cm}", font_size=40),
            MathTex(r"500\text{ mm} = 50\text{ cm}", font_size=40),
            MathTex(r"6\text{ mm} = 0{,}6\text{ cm}", font_size=40),
        ).arrange(RIGHT, buff=0.9).to_edge(DOWN, buff=1.0)
        fit(conv, config.frame_width - 1.2)
        rule = Text("mm → cm: del på 10", font_size=28, color=ACCENT).next_to(conv, UP, 0.45)
        with self.voiceover(
            f"{mark('plate')}Her er platen. Den er tynn, bare seks millimeter tykk. {mark('cm')}Massetettheten er i "
            "gram per kubikkcentimeter, så vi gjør om alle målene til centimeter: del på ti. "
            f"{mark('c1')}Tusen millimeter er hundre centimeter. {mark('c2')}Fem hundre millimeter er femti "
            f"centimeter. {mark('c3')}Og seks millimeter er null komma seks centimeter. Den er lett å bomme på."
        ):
            self.wait_until_bookmark("plate")
            self.play(FadeIn(plate), FadeIn(mm), run_time=1.2)
            self.wait_until_bookmark("cm")
            self.play(FadeIn(rule, shift=UP * 0.15))
            for key, row, old, new in zip(("c1", "c2", "c3"), conv, (mm[0], mm[2], mm[1]), (cm[0], cm[2], cm[1])):
                self.wait_until_bookmark(key)
                self.play(Write(row), Transform(old, new), run_time=1.0)
            self.play(Indicate(conv[2], color=ACCENT, scale_factor=1.1), run_time=1)
        self.clear()

        self.heading(5)
        steps = VGroup(
            MathTex(r"V = 100 \cdot 50 \cdot 0{,}6", font_size=46),
            MathTex(r"\phantom{V} = 5000 \cdot 0{,}6 = 3000\ \text{cm}^3", font_size=46),
            MathTex(r"m = 8 \cdot 3000 = 24\,000\ \text{g}", font_size=46),
            MathTex(r"24\,000\ \text{g} = 24\ \text{kg}", font_size=46),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(LEFT * 2.6 + UP * 0.4)
        steps[1].shift(RIGHT * (steps[0][0][1].get_x() - steps[1][0][0].get_x()))  # = under =; a phantom has no glyph
        answer =Text("Stålplaten veier 24 kg.", font_size=32, color=ACCENT).next_to(steps[3], RIGHT, 0.8)
        answer_box = SurroundingRectangle(VGroup(steps[3], answer), color=ACCENT, buff=0.2, corner_radius=0.08)
        check = VGroup(
            Text("Kontroll:", font_size=28, color=MUTED),
            MathTex(r"3000\text{ cm}^3 = 3\text{ L}", font_size=38, color=MUTED),
            Text("3 L vann veier 3 kg, og stål er 8 ganger så tett:", font_size=28, color=MUTED),
            MathTex(r"8 \cdot 3\text{ kg} = 24\text{ kg}", font_size=38, color=MUTED),
        )
        VGroup(check[0], check[1]).arrange(RIGHT, buff=0.3)
        VGroup(check[2], check[3]).arrange(RIGHT, buff=0.3)
        check = VGroup(VGroup(check[0], check[1]), VGroup(check[2], check[3])).arrange(DOWN, aligned_edge=LEFT,
                                                                                       buff=0.25)
        check.to_edge(DOWN, buff=0.5).to_edge(LEFT, buff=0.8)
        small = solid(3.6, 0.14, 1.8).move_to(RIGHT * 3.9 + UP * 1.6)
        small_dims = dims(small, r"100\text{ cm}", r"0{,}6\text{ cm}", r"50\text{ cm}", font_size=28)
        with self.voiceover(
            f"{mark('v')}Volumet er lengde ganger bredde ganger tykkelse: hundre ganger femti ganger null komma seks. "
            f"{mark('v2')}Hundre ganger femti er fem tusen. Fem tusen ganger null komma seks er tre tusen, for seks "
            "tideler av fem tusen er tre tusen. Volumet er tre tusen kubikkcentimeter."
        ):
            self.play(FadeIn(small), FadeIn(small_dims), run_time=0.8)
            self.wait_until_bookmark("v")
            self.play(Write(steps[0]), run_time=1.6)
            self.wait_until_bookmark("v2")
            self.play(Write(steps[1]), run_time=2)
        with self.voiceover(
            f"{mark('m')}Massen er åtte ganger tre tusen, altså tjuefire tusen gram. {mark('kg')}Del på tusen, så "
            f"får du tjuefire kilo. Stålplaten veier tjuefire kilo. {mark('check')}Er det rimelig? Tre tusen "
            "kubikkcentimeter er tre liter. Tre liter vann veier tre kilo, og stål er åtte ganger så tett. "
            "Åtte ganger tre er tjuefire. Det stemmer."
        ):
            self.wait_until_bookmark("m")
            self.play(Write(steps[2]), run_time=1.6)
            self.wait_until_bookmark("kg")
            self.play(Write(steps[3]), run_time=1.2)
            self.play(FadeIn(answer, shift=LEFT * 0.2), Create(answer_box))
            self.wait_until_bookmark("check")
            self.play(FadeIn(check[0]), run_time=1)
            self.play(FadeIn(check[1]), run_time=1)
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        f = MathTex(RULE, font_size=72).shift(UP * 1.5)
        box = SurroundingRectangle(f, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            MarkupText("1. Massetetthet er masse delt på volum, ofte i g/cm<sup>3</sup>", font_size=28),
            MarkupText("2. Finn massen: <i>m</i> = <i>ρ</i> · <i>V</i>", font_size=28),
            MarkupText("3. Gjør om lengdene til cm før du regner ut volumet", font_size=28),
            MarkupText("4. Fra gram til kilo: del på 1000", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(box, DOWN, 0.55)
        fit(recap, config.frame_width - 1.5)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        fit(more, config.frame_width - 1)
        with self.voiceover(
            "Kort oppsummert: massetetthet er masse delt på volum, rho er lik m delt på V. Enheten er ofte gram per "
            f"kubikkcentimeter. {mark('r2')}Kjenner du volumet, finner du massen med m er lik rho ganger V. "
            f"{mark('r3')}Er målene i millimeter, gjør du dem om til centimeter før du regner ut volumet. "
            f"{mark('r4')}Og vil du ha svaret i kilo, deler du grammene på tusen. {mark('more')}Vil du øve mer, "
            "finner du oppgaver med hint og løsningsforslag på Enkel Lærings pensumhjelp. Lenken ligger i "
            "beskrivelsen."
        ):
            self.play(FadeIn(box), Write(f))
            self.play(FadeIn(recap[0], shift=RIGHT * 0.2))
            for i in (2, 3, 4):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(recap[i - 1], shift=RIGHT * 0.2), run_time=0.6)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)

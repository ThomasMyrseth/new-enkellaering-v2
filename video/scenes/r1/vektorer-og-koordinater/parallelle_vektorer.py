"""Parallelle vektorer · Matematikk R1 · Vektorer i planet · Vektorer på koordinatform.

Content: server/knowledge_base/r1/vektorer/vektorer-og-koordinater.md, rule «Parallelle vektorer», and the key
point «Tre punkter ligger på en rett linje når AB ∥ AC».
Exam task: Eksamen R1 vår 2024 (REA3056, LK20), del 1, oppgave 4a, Utdanningsdirektoratet, PDF page 12
(bokmål).
The solutions are our own. Every number on screen was checked with sympy: v = [−3, 2] gives 2v = [−6, 4] and
−2v = [6, −4] = u, and |u| = 2|v|; in the intro u runs (1, 4)→(7, 0) and v (6, 4)→(3, 6); 6 = t · (−3) and
−4 = t · 2 both give t = −2; A(1, 2), B(3, 5), C(7, 11) give AB = [2, 3], AC = [6, 9] = 3 · AB, and C(7, 10)
gives AC = [6, 8], where 3 · 3 = 9 ≠ 8; [6, −4] and [3, 1] give t = 2 from x and t = −4 from y; A(3, 0),
B(0, 2), C(0, 4), D(6, 0) give AB = [−3, 2], CD = [6, −4] = −2 · AB, AC = [−3, 4] with t = 1 from x and
1 · 2 = 2 ≠ 4; the exam's A(3, 4), B(−1, −2), C(3 + t, 2t) give AB = [−4, −6], AC = [t, 2t − 4], and
AC = k · AB gives t = −4k, 2(−4k) − 4 = −8k − 4 = −6k, k = −2 and t = 8, so C(11, 16) and
AC = [8, 12] = −2 · AB (the test x₁y₂ − x₂y₁ = 0 also gives only t = 8); C moves on y = 2x − 6, which meets the
line AB, y = 3x/2 − 1/2, in (11, 16).

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/r1/vektorer-og-koordinater/parallelle_vektorer.py ParalleleVektorer
With voice:            uv run manim -ql scenes/r1/vektorer-og-koordinater/parallelle_vektorer.py ParalleleVektorer
Final:                 uv run manim -qh scenes/r1/vektorer-og-koordinater/parallelle_vektorer.py ParalleleVektorer
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, BG, FG, FILL, FONT, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

RULE = r"\vec{u} \parallel \vec{v} \;\Leftrightarrow\; \vec{u} = t\,\vec{v}"
TITLE = "Når er to vektorer parallelle? | R1 matematikk"
TOPIC_URL = "enkellaering.no/pensum/r1/vektorer/vektorer-og-koordinater"
AGENDA = [
    "Hva betyr parallelle vektorer?",
    "Finn t, og sjekk",
    "Tre punkter på en linje",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]
V, U, W = (-3, 2), (6, -4), (3, 1)  # u = −2v; w is the one that is not parallel
RIGHT_COL = 0.35  # left edge of the maths column, right of the grid


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def plane(x_range, y_range, unit: float, step: int = 1) -> NumberPlane:
    """A light grid with the same scale on both axes, so parallel arrows look parallel."""
    grid = NumberPlane(
        x_range=[*x_range, step], y_range=[*y_range, step],
        x_length=(x_range[1] - x_range[0]) * unit, y_length=(y_range[1] - y_range[0]) * unit,
        background_line_style={"stroke_color": LINE, "stroke_width": 2, "stroke_opacity": 1},
        axis_config={"stroke_color": AXIS, "stroke_width": 2},
    )
    grid.box = (x_range, y_range)
    return grid


def arrow(start, end, color=FG) -> Arrow:
    return Arrow(start, end, buff=0, color=color, stroke_width=6, max_tip_length_to_length_ratio=0.12)


def vec(grid, a, b, color=FG) -> Arrow:
    """An arrow between grid points, drawn above the dashed lines."""
    return arrow(grid.c2p(*a), grid.c2p(*b), color).set_z_index(1)


def tag(a: Arrow, tex: str, color=FG, side: int = 1, off: float = 0.3, font_size: float = 36) -> MathTex:
    """A name beside the middle of an arrow; side 1 is left of the arrow's direction, −1 right."""
    perp = rotate_vector(normalize(a.get_end() - a.get_start()), side * PI / 2)
    return MathTex(tex, font_size=font_size, color=color).move_to(a.get_center() + perp * off)


def point(grid, xy, name: str, direction, color=MUTED, font_size: float = 28, coords: bool = True) -> VGroup:
    """A dot with «Name(x, y)», on a white patch so grid lines don't run through the text."""
    p = grid.c2p(*xy)
    text = f"{name}({xy[0]},\\, {xy[1]})" if coords else name
    label = MathTex(text, font_size=font_size, color=color).next_to(p, direction, 0.12)
    label.add_background_rectangle(color=BG, opacity=0.85, buff=0.04).set_z_index(3)  # above the dashed lines
    return VGroup(Dot(p, radius=0.07, color=FG), label)


def through(grid, p, d, color=MUTED) -> DashedLine:
    """The line through p with direction d, cut off at the edges of the grid."""
    lo, hi = -1e9, 1e9
    for pi, di, (a, b) in zip(p, d, grid.box):
        if di:
            s1, s2 = sorted(((a - pi) / di, (b - pi) / di))
            lo, hi = max(lo, s1), min(hi, s2)
    ends = [grid.c2p(p[0] + s * d[0], p[1] + s * d[1]) for s in (lo, hi)]
    return DashedLine(*ends, color=color, stroke_width=3, dash_length=0.12)


class ParalleleVektorer(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.find_t()
        self.three_points()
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

    def apart_picture(self, unit: float, center) -> VGroup:
        """u = [6, −4] and v = [−3, 2] in different places. Parts: .grid .u .v .lu .lv, and .lines (not in the group)"""
        g = VGroup()
        g.grid = plane((-0.5, 7.5), (-0.5, 6.5), unit).move_to(center)
        g.u, g.v = vec(g.grid, (1, 4), (7, 0)), vec(g.grid, (6, 4), (3, 6), ACCENT)
        g.lu = tag(g.u, r"\vec{u}", side=-1, off=0.35)
        g.lv = tag(g.v, r"\vec{v}", ACCENT, side=-1, off=0.35)
        g.lines = VGroup(through(g.grid, (1, 4), U, AXIS), through(g.grid, (6, 4), V, AXIS))
        g.add(g.grid, g.u, g.v, g.lu, g.lv)
        return g

    def origin_grid(self) -> NumberPlane:
        """Room for v, 2v and −2v from the origin."""
        return plane((-6.5, 6.5), (-4.5, 4.5), 0.52).move_to(LEFT * 3.6 + DOWN * 0.45)

    # --- intro: two parallel arrows that look different, then the agenda -------------------

    def intro(self):
        pic = self.apart_picture(0.62, LEFT * 3.8 + DOWN * 0.1)

        title = fit(Text("Parallelle vektorer", font_size=60, weight=BOLD), 6.4)
        sub = Text("Matematikk R1 · Vektorer", font_size=26, color=MUTED)
        rule = MathTex(RULE, font_size=50)
        rule_card = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.12,
                                         fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(rule_card, rule)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(pic, right, brand)

        with self.voiceover(
            "Her er to vektorer, u og v. De peker hver sin vei, og u er dobbelt så lang som v. "
            f"{mark('par')}Likevel er de parallelle. {mark('how')}Men hvordan ser du det, bare fra koordinatene? "
            f"{mark('rule')}Regelen er kort: to vektorer er parallelle når den ene er et tall ganger den andre."
        ):
            self.play(Indicate(VGroup(pic.u, pic.lu), color=FG, scale_factor=1.05),
                      Indicate(VGroup(pic.v, pic.lv), color=ACCENT, scale_factor=1.05), run_time=1.5)
            self.wait_until_bookmark("par")
            self.play(Create(pic.lines), run_time=1.5)
            self.wait_until_bookmark("rule")
            self.play(Circumscribe(rule_card, color=ACCENT, fade_out=True), run_time=1.5)

        # The agenda: times come from the previous render (see enkel/chapters.py).
        names = VGroup(*(Text(t, font_size=30) for t in AGENDA)).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        times = VGroup()
        for name, t in zip(names, AGENDA):
            shown = self.chapters.shown(t)
            time = Text(shown or "–:––", font_size=30, color=ACCENT if shown else LINE).next_to(name, LEFT, 0.45)
            times.add(time.align_to(name[0], DOWN))  # on the baseline: each title starts with a capital
        head = Text("I denne videoen", font_size=28, color=MUTED)
        agenda = fit(VGroup(head, VGroup(times, names)).arrange(DOWN, aligned_edge=LEFT, buff=0.5), 6.3)
        agenda.move_to(RIGHT * 3.5)
        rows = [VGroup(tm, nm) for tm, nm in zip(times, names)]
        with self.voiceover(
            f"I denne videoen ser vi først {mark('r1')}hva det betyr at to vektorer er parallelle. "
            f"{mark('r2')}Så sjekker vi det med koordinatene, {mark('r3')}og bruker det til å finne ut om tre "
            f"punkter ligger på en rett linje. {mark('r4')}Vi tar de vanligste feilene, {mark('r5')}løser en ekte "
            f"eksamensoppgave, {mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(pic, pic.lines, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva betyr parallelle vektorer ------------------------------------------------------

    def what_it_is(self):
        self.section(1)
        grid = self.origin_grid()
        o = (0, 0)
        v = vec(grid, o, V, ACCENT).set_z_index(2)
        lv = tag(v, r"\vec{v}", ACCENT, side=1)
        two = vec(grid, o, (2 * V[0], 2 * V[1]))
        ltwo = tag(Line(grid.c2p(*V), grid.c2p(2 * V[0], 2 * V[1])), r"2\vec{v}", side=1)
        minus = vec(grid, o, U)
        lminus = tag(minus, r"-2\vec{v}", side=1, off=0.45)
        lu = tag(minus, r"\vec{u}", side=-1, off=0.35)
        line = through(grid, o, V, AXIS)

        given = MathTex(r"\vec{v} = [-3,\ 2]", font_size=44, color=ACCENT)
        r2 = MathTex(r"2\vec{v} = [-6,\ 4]", font_size=44)
        r2t = Text("samme retning", font_size=26, color=MUTED)
        r3 = MathTex(r"-2\vec{v} = [6,\ -4]", font_size=44)
        r3u = MathTex(r"= \vec{u}", font_size=44)
        r3t = Text("motsatt retning", font_size=26, color=MUTED)
        given.set_x(RIGHT_COL, LEFT).set_y(2.45)
        r2.set_x(RIGHT_COL, LEFT).set_y(1.6)
        r3.set_x(RIGHT_COL, LEFT).set_y(0.75)
        r3u.next_to(r3, RIGHT, 0.15)
        r2t.next_to(r3u, RIGHT, 0.35).set_y(r2.get_y())
        r3t.next_to(r3u, RIGHT, 0.35)

        with self.voiceover(
            "To vektorer er parallelle når de har samme retning eller motsatt retning. "
            f"{mark('v')}Her er vektor v, med koordinatene minus tre og to. "
            f"{mark('two')}Ganger du v med to, ganger du begge koordinatene med to, og får minus seks og fire. "
            f"{mark('same')}Den nye vektoren peker samme vei som v, og er dobbelt så lang. "
            f"{mark('neg')}Ganger du med minus to i stedet, får du seks og minus fire. "
            f"{mark('flip')}Nå peker pilen motsatt vei, men den ligger langs den samme linja. "
            f"{mark('u')}Det er vektor u fra starten."
        ):
            self.play(FadeIn(grid), run_time=0.8)
            self.wait_until_bookmark("v")
            self.play(GrowArrow(v), FadeIn(lv), Write(given), run_time=1.2)
            self.wait_until_bookmark("two")
            self.play(GrowArrow(two), FadeIn(ltwo), Write(r2), run_time=1.5)
            self.wait_until_bookmark("same")
            self.play(FadeIn(r2t, shift=LEFT * 0.1))
            self.wait_until_bookmark("neg")
            self.play(GrowArrow(minus), FadeIn(lminus), Write(r3), run_time=1.5)
            self.wait_until_bookmark("flip")
            self.play(Create(line), FadeIn(r3t, shift=LEFT * 0.1), run_time=1.2)
            self.wait_until_bookmark("u")
            self.play(Write(r3u), FadeIn(lu), run_time=0.8)

        rule = MathTex(RULE, font_size=48)
        card = SurroundingRectangle(rule, color=ACCENT, buff=0.25, corner_radius=0.1, fill_color=FILL, fill_opacity=0.35)
        nonzero = MathTex(r"\vec{v} \neq \vec{0}", font_size=30, color=MUTED)
        signs = VGroup(*(
            VGroup(MathTex(tex, font_size=40), Text(text, font_size=26)).arrange(RIGHT, buff=0.4)
            for tex, text in ((r"t > 0", "samme retning"), (r"t < 0", "motsatt retning"),
                              (r"|t|", "ganger så lang"))
        )).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        for row in signs:
            row[1].align_to(signs[0][1], LEFT)
        VGroup(VGroup(card, rule), signs).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        VGroup(card, rule, signs).set_x(RIGHT_COL, LEFT).set_y(-1.85)
        nonzero.next_to(card, RIGHT, 0.3)
        with self.voiceover(
            f"{mark('rule')}Det er regelen: vektor u er parallell med vektor v når u er lik et tall t ganger v. "
            f"{mark('zero')}Vektor v kan ikke være nullvektoren. "
            f"{mark('pos')}Er t positiv, har vektorene samme retning. {mark('negt')}Er t negativ, har de motsatt "
            f"retning. {mark('len')}Og tallet uten fortegn sier hvor mange ganger så lang den nye vektoren er. "
            "Her er t lik minus to: motsatt vei, og dobbelt så lang."
        ):
            self.wait_until_bookmark("rule")
            self.play(FadeIn(card), Write(rule), run_time=1.8)
            self.wait_until_bookmark("zero")
            self.play(FadeIn(nonzero))
            self.wait_until_bookmark("pos")
            self.play(FadeIn(signs[0], shift=UP * 0.1), Indicate(r2t, color=ACCENT, scale_factor=1.1))
            self.wait_until_bookmark("negt")
            self.play(FadeIn(signs[1], shift=UP * 0.1), Indicate(r3t, color=ACCENT, scale_factor=1.1))
            self.wait_until_bookmark("len")
            self.play(FadeIn(signs[2], shift=UP * 0.1), Indicate(minus, color=FG, scale_factor=1.03), run_time=1.2)
        self.wait(0.5)
        self.clear()

    # --- 2 · finn t, og sjekk -------------------------------------------------------------------

    def find_t(self):
        self.section(2)
        grid = self.origin_grid()
        o = (0, 0)
        v, u = vec(grid, o, V, ACCENT).set_z_index(2), vec(grid, o, U)
        pic = VGroup(grid, through(grid, o, V, AXIS), u, v, tag(v, r"\vec{v}", ACCENT, side=1),
                     tag(u, r"\vec{u}", side=-1, off=0.35))

        given = MathTex(r"\vec{u} = [6,\ -4] \qquad \vec{v} = [-3,\ 2]", font_size=42)
        eq = MathTex(r"[6,\ -4] = t \cdot [-3,\ 2]", font_size=44)
        sx = MathTex(r"x:", r"\quad 6 = t \cdot (-3)", r"\quad\Rightarrow\quad t = -2", font_size=42)
        sy = MathTex(r"y:", r"\quad -4 = t \cdot 2", r"\quad\Rightarrow\quad t = -2", font_size=42)
        concl = VGroup(MathTex(r"\vec{u} = -2\,\vec{v}", font_size=46),
                       Text("parallelle", font_size=30)).arrange(RIGHT, buff=0.4)
        diff = Text("Ulik t for x og y: ikke parallelle", font_size=26, color=MUTED)
        col = VGroup(given, eq, VGroup(sx, sy).arrange(DOWN, aligned_edge=LEFT, buff=0.3), concl, diff)
        col.arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        col.set_x(RIGHT_COL, LEFT).set_y(-0.25)
        sy[1:].align_to(sx[1], LEFT)
        box = SurroundingRectangle(concl, color=ACCENT, buff=0.18, corner_radius=0.08)

        with self.voiceover(
            "Men hvordan finner du t når du bare har koordinatene? "
            f"{mark('eq')}Skriv at u er lik t ganger v: seks, minus fire er lik t ganger minus tre, to. "
            f"{mark('x')}Se først på x-koordinatene. Seks er lik t ganger minus tre, så t er minus to. "
            f"{mark('y')}Så y-koordinatene. Minus fire er lik t ganger to, så t er minus to her også. "
            f"{mark('same')}Det er samme t for begge koordinatene. Derfor er u og v parallelle, og u er minus to "
            f"ganger v. {mark('diff')}Får du to forskjellige verdier for t, er vektorene ikke parallelle. Da finnes "
            "det ikke ett tall som passer for begge."
        ):
            self.play(FadeIn(pic), Write(given), run_time=1.2)
            self.wait_until_bookmark("eq")
            self.play(Write(eq), run_time=1.5)
            for key, s in (("x", sx), ("y", sy)):
                self.wait_until_bookmark(key)
                self.play(Write(s[:2]), run_time=1.2)
                self.play(Write(s[2]))
            self.wait_until_bookmark("same")
            self.play(Indicate(sx[2], color=ACCENT), Indicate(sy[2], color=ACCENT))
            self.play(FadeIn(concl), Create(box))
            self.wait_until_bookmark("diff")
            self.play(FadeIn(diff, shift=UP * 0.1))
        self.wait(0.5)
        self.clear()

    # --- 3 · tre punkter på en linje ------------------------------------------------------------

    def three_points(self):
        self.section(3)
        A, B, C, C2 = (1, 2), (3, 5), (7, 11), (7, 10)
        grid = plane((-0.5, 8.5), (-0.5, 12.5), 0.42).move_to(LEFT * 4.55 + DOWN * 0.55)
        pa, pb, pc = point(grid, A, "A", RIGHT), point(grid, B, "B", LEFT), point(grid, C, "C", LEFT)
        pc2 = point(grid, C2, "C", RIGHT)
        ab, ac = vec(grid, A, B).set_z_index(2), vec(grid, A, C, ACCENT)
        ac2 = vec(grid, A, C2, ACCENT)
        line = through(grid, A, (2, 3), AXIS)

        left = -1.7
        s1 = MathTex(r"\overrightarrow{AB} = [3 - 1,\ 5 - 2] = [2,\ 3]", font_size=40)
        s2 = MathTex(r"\overrightarrow{AC} = [7 - 1,\ 11 - 2] = [6,\ 9]", font_size=40, color=ACCENT)
        s3 = MathTex(r"[6,\ 9] = 3 \cdot [2,\ 3]", r"\quad\Rightarrow\quad \overrightarrow{AC} = 3 \cdot \overrightarrow{AB}",
                     font_size=40)
        s4 = Text("A, B og C ligger på en rett linje", font_size=28)
        top = VGroup(s1, s2, s3, s4).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        top.set_x(left, LEFT).set_y(2.6, UP)
        box = SurroundingRectangle(s4, color=ACCENT, buff=0.15, corner_radius=0.08)

        with self.voiceover(
            "Parallelle vektorer hjelper deg å avgjøre om tre punkter ligger på en rett linje. "
            f"{mark('pts')}Her er A, én, to, B, tre, fem, og C, sju, elleve. "
            f"{mark('ab')}Regn ut vektorene fra A til de to andre punktene. A-B er to, tre. {mark('ac')}A-C er seks, ni. "
            f"{mark('t')}Seks er tre ganger to, og ni er tre ganger tre. Samme t, lik tre, for begge koordinatene. "
            f"{mark('line')}Da er A-C parallell med A-B. Og begge starter i A, så de ligger langs den samme linja "
            f"gjennom A. {mark('yes')}Altså ligger A, B og C på en rett linje."
        ):
            self.play(FadeIn(grid), run_time=0.8)
            self.wait_until_bookmark("pts")
            self.play(LaggedStart(FadeIn(pa), FadeIn(pb), FadeIn(pc), lag_ratio=0.5), run_time=1.5)
            self.wait_until_bookmark("ab")
            self.play(GrowArrow(ab), Write(s1), run_time=1.5)
            self.wait_until_bookmark("ac")
            self.play(GrowArrow(ac), Write(s2), run_time=1.5)
            self.wait_until_bookmark("t")
            self.play(Write(s3[0]), run_time=1.2)
            self.play(Write(s3[1]))
            self.wait_until_bookmark("line")
            self.play(Create(line), run_time=1.2)
            self.wait_until_bookmark("yes")
            self.play(FadeIn(s4), Create(box))

        s5 = MathTex(r"C(7,\ 10):", r"\quad \overrightarrow{AC} = [6,\ 8]", font_size=40, color=ACCENT)
        s6 = MathTex(r"x:\ 6 = 3 \cdot 2", r"\qquad y:\ 3 \cdot 3 = 9 \neq 8", font_size=40)
        s7 = Text("C ligger ikke på linja", font_size=28)
        bottom = VGroup(s5, s6, s7).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        bottom.set_x(left, LEFT).next_to(box, DOWN, 0.6).set_x(left, LEFT)
        with self.voiceover(
            f"{mark('move')}Flytter du C ett hakk ned, til sju, ti, blir A-C seks, åtte. "
            f"{mark('x')}x-koordinaten gir fortsatt t lik tre, {mark('y')}men tre ganger tre er ni, ikke åtte. "
            f"{mark('no')}Da er vektorene ikke parallelle, og C ligger ikke på linja."
        ):
            self.wait_until_bookmark("move")
            self.play(ReplacementTransform(pc, pc2), ReplacementTransform(ac, ac2), Write(s5), run_time=1.5)
            self.wait_until_bookmark("x")
            self.play(Write(s6[0]))
            self.wait_until_bookmark("y")
            self.play(Write(s6[1]))
            self.wait_until_bookmark("no")
            self.play(FadeIn(s7), Indicate(pc2, color=ACCENT, scale_factor=1.2))
        self.wait(0.5)
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        grid = self.origin_grid()
        o = (0, 0)
        u, w = vec(grid, o, U), vec(grid, o, W, ACCENT)
        pic = VGroup(grid, u, tag(u, r"\vec{u}", side=-1, off=0.35))
        lw = tag(w, r"\vec{w}", ACCENT, side=1)

        head = Text("Bare den ene koordinaten", font_size=28, color=MUTED)
        given = MathTex(r"\vec{u} = [6,\ -4] \qquad \vec{w} = [3,\ 1]", font_size=42)
        sx = MathTex(r"x:\quad 6 = t \cdot 3 \;\Rightarrow\; t = 2", font_size=42)
        wrong = Text("så de er parallelle", font_size=28, color=RED)
        sy = MathTex(r"y:\quad -4 = t \cdot 1 \;\Rightarrow\; t = -4", font_size=42, color=GREEN)
        right = VGroup(MathTex(r"t = 2 \neq -4", font_size=42, color=GREEN),
                       Text("ikke parallelle", font_size=28, color=GREEN)).arrange(RIGHT, buff=0.35)
        tip = Text("Regn ut t fra begge koordinatene", font_size=26, color=MUTED)
        col = VGroup(head, given, sx, wrong, sy, right, tip).arrange(DOWN, aligned_edge=LEFT, buff=0.36)
        tip.shift(DOWN * 0.25)
        col.set_x(RIGHT_COL, LEFT).set_y(-0.2)
        with self.voiceover(
            "Den vanligste feilen er å sjekke bare den ene koordinaten. "
            f"{mark('vecs')}Ta vektor u, seks, minus fire, og en ny vektor w, tre, én. "
            f"{mark('x')}x-koordinatene gir seks er lik t ganger tre, altså t lik to. "
            f"{mark('wrong')}Mange stopper her og sier at vektorene er parallelle. "
            f"{mark('y')}Men sjekk y-koordinatene: minus fire er lik t ganger én, altså t lik minus fire. "
            f"{mark('two')}To forskjellige verdier for t, så vektorene er ikke parallelle. "
            f"{mark('pic')}På tegningen ser du at de peker i helt forskjellige retninger. "
            f"{mark('tip')}Regn alltid ut t fra begge koordinatene."
        ):
            self.play(FadeIn(pic), FadeIn(head), run_time=1)
            self.wait_until_bookmark("vecs")
            self.play(Write(given), GrowArrow(w), FadeIn(lw), run_time=1.5)
            self.wait_until_bookmark("x")
            self.play(Write(sx), run_time=1.5)
            self.wait_until_bookmark("wrong")
            self.play(FadeIn(wrong))
            self.wait_until_bookmark("y")
            self.play(Write(sy), run_time=1.5)
            self.wait_until_bookmark("two")
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.play(FadeIn(right))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("pic")
            self.play(Indicate(VGroup(u, w, lw), color=ACCENT, scale_factor=1.03), run_time=1.2)
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

        self.heading(4)
        pic = self.apart_picture(0.62, LEFT * 3.8 + DOWN * 0.5)
        head = Text("Parallell betyr ikke like lang", font_size=28, color=MUTED)
        wrong = VGroup(Text("«Ulik lengde og motsatt retning,", font_size=28, color=RED),
                       Text("så de er ikke parallelle»", font_size=28, color=RED)).arrange(DOWN, aligned_edge=LEFT,
                                                                                         buff=0.15)
        right = VGroup(MathTex(r"\vec{u} = -2\,\vec{v}", font_size=46, color=GREEN),
                       Text("parallelle", font_size=28, color=GREEN)).arrange(RIGHT, buff=0.4)
        meaning = Text("t = −2: motsatt vei, dobbelt så lang", font_size=26, color=MUTED)
        tip = VGroup(Text("Like vektorer er bare tilfellet", font_size=26, color=MUTED),
                     MathTex(r"t = 1", font_size=38, color=MUTED)).arrange(RIGHT, buff=0.2)
        tip[1].align_to(tip[0], DOWN)
        col = VGroup(head, wrong, right, meaning, tip).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        col.set_x(RIGHT_COL, LEFT).set_y(-0.2)
        with self.voiceover(
            "Den andre feilen er å tro at parallelle vektorer må være like lange, eller peke samme vei. "
            f"{mark('uv')}Vektor u og vektor v fra starten er ikke like lange, og de peker motsatt vei. "
            f"{mark('wrong')}Likevel er de parallelle, {mark('right')}fordi u er minus to ganger v. "
            f"{mark('lines')}De ligger langs parallelle linjer, og det er alt parallell betyr. "
            f"{mark('eq')}Er t lik én, er vektorene like. Det er bare ett spesialtilfelle."
        ):
            self.play(FadeIn(pic), FadeIn(head), run_time=1)
            self.wait_until_bookmark("uv")
            self.play(FadeIn(wrong), run_time=1)
            self.wait_until_bookmark("wrong")
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right), FadeIn(meaning), run_time=1.5)
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("lines")
            self.play(Create(pic.lines), run_time=1.2)
            self.wait_until_bookmark("eq")
            self.play(FadeIn(tip))
        self.clear()

        self.heading(4)
        A, B, C, D = (3, 0), (0, 2), (0, 4), (6, 0)
        grid = plane((-0.5, 6.5), (-0.5, 4.5), 0.8).move_to(LEFT * 3.55 + DOWN * 0.45)
        names = VGroup(*(point(grid, p, n, d, coords=False, font_size=34)
                         for p, n, d in ((A, "A", DOWN), (B, "B", UR), (C, "C", UR), (D, "D", DOWN))))
        ab, cd = vec(grid, A, B), vec(grid, C, D)
        lines = VGroup(through(grid, A, V, AXIS), through(grid, C, V, AXIS))
        ac = vec(grid, A, C, GREEN)

        head = Text("Felles punkt", font_size=28, color=MUTED)
        given = MathTex(r"A(3,\ 0) \quad B(0,\ 2) \quad C(0,\ 4) \quad D(6,\ 0)", font_size=38, color=MUTED)
        par = MathTex(r"\overrightarrow{AB} = [-3,\ 2] \qquad \overrightarrow{CD} = [6,\ -4] = -2 \cdot \overrightarrow{AB}",
                      font_size=38)
        wrong = Text("«Da ligger A, B, C og D på én linje»", font_size=28, color=RED)
        fix = MathTex(r"\overrightarrow{AC} = [-3,\ 4]:", r"\quad x:\ t = 1", r"\qquad y:\ 1 \cdot 2 = 2 \neq 4",
                      font_size=38, color=GREEN)
        concl = Text("C ligger ikke på linja gjennom A og B", font_size=28, color=GREEN)
        tip = Text("Sammenlign vektorer med et felles punkt", font_size=26, color=MUTED)
        col = VGroup(head, given, par, wrong, fix, concl, tip)
        for m in col:
            fit(m, 6.9)
        col.arrange(DOWN, aligned_edge=LEFT, buff=0.36)
        tip.shift(DOWN * 0.2)
        col.set_x(-0.1, LEFT).set_y(-0.2)
        with self.voiceover(
            "Den tredje feilen gjelder punkter på en linje. "
            f"{mark('pts')}Her er vektor A-B lik minus tre, to, og vektor C-D lik seks, minus fire. "
            f"{mark('par')}C-D er minus to ganger A-B, så de er parallelle. "
            f"{mark('wrong')}Men det betyr ikke at A, B, C og D ligger på samme linje. "
            f"{mark('lines')}De ligger på to parallelle linjer. "
            f"{mark('fix')}Vektorene må ha et felles punkt. Sammenlign A-B med A-C, som begge starter i A. "
            f"{mark('ac')}A-C er minus tre, fire. x-koordinatene gir t lik én, men én ganger to er to, ikke fire. "
            f"{mark('no')}Så C ligger ikke på linja gjennom A og B."
        ):
            self.play(FadeIn(grid), FadeIn(names), FadeIn(head), FadeIn(given), run_time=1)
            self.wait_until_bookmark("pts")
            self.play(GrowArrow(ab), GrowArrow(cd), run_time=1.2)
            self.wait_until_bookmark("par")
            self.play(Write(par), run_time=1.5)
            self.wait_until_bookmark("wrong")
            self.play(FadeIn(wrong))
            self.wait_until_bookmark("lines")
            self.play(Create(lines), run_time=1.2)
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("fix")
            self.play(GrowArrow(ac), Write(fix[0]), run_time=1.2)
            self.wait_until_bookmark("ac")
            self.play(Write(fix[1:]), run_time=1.5)
            self.wait_until_bookmark("no")
            self.play(FadeIn(concl), FadeIn(tip))
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen R1 vår 2024 · Del 1 · Oppgave 4a", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        # MarkupText, not Text with t2s: t2s shifts the baseline after the italic letters.
        task = VGroup(
            MarkupText("Vi har gitt tre punkter <i>A</i>(3, 4), <i>B</i>(−1, −2) og <i>C</i>(3 + <i>t</i>, 2<i>t</i>) "
                       "der <i>t</i> ∈ ℝ.", font=FONT, font_size=30, color=FG),
            MarkupText("a) Bestem <i>t</i> slik at punktene <i>A</i>, <i>B</i> og <i>C</i> ligger på en rett linje.",
                       font=FONT, font_size=30, color=FG),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        fit(task, config.frame_width - 1.6)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.6)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra del én av R1-eksamen våren 2024. Del én er uten hjelpemidler. "
            f"{mark('task')}Vi har gitt tre punkter: A, tre, fire, B, minus én, minus to, og C, tre pluss t, to t, "
            f"der t er et reelt tall. {mark('a')}Bestem t slik at punktene A, B og C ligger på en rett linje. "
            "Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task[0]), run_time=2.5)
            self.wait_until_bookmark("a")
            self.play(Write(task[1]), run_time=1.5)
        self.wait(1)
        self.clear()

        self.heading(5)
        A, B = (3, 4), (-1, -2)
        grid = plane((-2, 12), (-4, 18), 0.26, step=2).move_to(LEFT * 4.85 + DOWN * 0.5)
        t = ValueTracker(2)

        def C():
            return grid.c2p(3 + t.get_value(), 2 * t.get_value())

        line = through(grid, A, (2, 3), AXIS)
        track = through(grid, (3, 0), (1, 2), ACCENT).set_opacity(0.45)
        pa, pb = point(grid, A, "A", UL, font_size=26), point(grid, B, "B", DR, font_size=26)
        ab = vec(grid, A, B)
        ac = always_redraw(lambda: arrow(grid.c2p(*A), C(), color=ACCENT).set_z_index(1))
        c_dot = always_redraw(lambda: Dot(C(), radius=0.08, color=ACCENT).set_z_index(2))
        c_name = always_redraw(lambda: MathTex("C", font_size=30, color=ACCENT).next_to(C(), RIGHT, 0.12))
        readout = always_redraw(lambda: MathTex(f"t = {round(t.get_value())}", font_size=32, color=ACCENT)
                                .move_to(grid.c2p(0.5, 16), LEFT))
        moving = VGroup(ac, c_dot, c_name, readout)

        left = -2.3
        s1 = MathTex(r"\overrightarrow{AB} = [-1 - 3,\ -2 - 4] = [-4,\ -6]", font_size=38)
        s2 = MathTex(r"\overrightarrow{AC} = [3 + t - 3,\ 2t - 4] = [t,\ 2t - 4]", font_size=38, color=ACCENT)
        s3 = MathTex(r"\overrightarrow{AC} = k \cdot \overrightarrow{AB}:", r"\quad [t,\ 2t - 4] = [-4k,\ -6k]",
                     font_size=38)
        s4 = MathTex(r"x:\quad t = -4k", font_size=38)
        s5 = MathTex(r"y:\quad 2(-4k) - 4 = -6k", font_size=38)
        s6 = MathTex(r"-8k - 4 = -6k", r"\quad\Rightarrow\quad -2k = 4", r"\quad\Rightarrow\quad k = -2", font_size=38)
        s7 = MathTex(r"t = -4 \cdot (-2) = 8", font_size=42)
        stack = VGroup(s1, s2, s3, s4, s5, s6, s7)
        for s in stack:
            fit(s, 9.0)
        stack.arrange(DOWN, aligned_edge=LEFT, buff=0.3).set_y(2.65, UP).set_x(left, LEFT)
        s6.align_to(s5[0][2], LEFT)
        box = SurroundingRectangle(s7, color=ACCENT, buff=0.15, corner_radius=0.08)
        check = MathTex(r"\overrightarrow{AC} = [8,\ 12] = -2 \cdot \overrightarrow{AB}", font_size=36, color=MUTED)
        check.next_to(s7, RIGHT, 0.9)
        c_final = MathTex(r"C(11,\ 16)", font_size=26, color=ACCENT)

        with self.voiceover(
            f"Start med en skisse. {mark('pts')}Her er A og B, og linja gjennom dem. "
            f"{mark('slide')}Punktet C flytter seg når t endrer seg. Vi skal finne den t-en som legger C på linja. "
            f"{mark('ab')}Bruk vektorer med felles punkt A. A-B er minus én minus tre, og minus to minus fire. "
            f"Det gir minus fire, minus seks. {mark('ac')}A-C er tre pluss t minus tre, og to t minus fire. "
            "Det gir t, og to t minus fire."
        ):
            self.play(FadeIn(grid), run_time=0.8)
            self.wait_until_bookmark("pts")
            self.play(FadeIn(pa), FadeIn(pb), GrowArrow(ab), Create(line), run_time=1.5)
            self.wait_until_bookmark("slide")
            self.play(Create(track), FadeIn(moving), run_time=1)
            self.play(t.animate.set_value(0), run_time=1.5)
            self.play(t.animate.set_value(5), run_time=2)
            self.wait_until_bookmark("ab")
            self.play(Write(s1), Indicate(ab, color=FG, scale_factor=1.05), run_time=1.8)
            self.wait_until_bookmark("ac")
            self.play(Write(s2), run_time=1.8)

        with self.voiceover(
            f"{mark('k')}Punktene ligger på en linje når A-C er et tall ganger A-B. Bokstaven t er allerede brukt "
            f"i oppgaven, så vi kaller tallet k. {mark('eq')}Da er t, to t minus fire lik minus fire k, minus seks k. "
            f"{mark('x')}x-koordinatene gir t lik minus fire k. {mark('y')}Sett det inn i y-koordinatene: to ganger "
            f"minus fire k, minus fire, er lik minus seks k. {mark('solve')}Det gir minus åtte k minus fire er lik "
            f"minus seks k. {mark('k2')}Altså er minus to k lik fire, {mark('k3')}og k er minus to. "
            f"{mark('t')}Da er t lik minus fire ganger minus to, altså åtte."
        ):
            self.wait_until_bookmark("k")
            self.play(Write(s3[0]))
            self.wait_until_bookmark("eq")
            self.play(Write(s3[1]), run_time=1.5)
            for key, s in (("x", s4), ("y", s5), ("solve", s6[0]), ("k2", s6[1]), ("k3", s6[2])):
                self.wait_until_bookmark(key)
                self.play(Write(s), run_time=1.2)
            self.wait_until_bookmark("t")
            self.play(Write(s7), run_time=1.2)
            self.play(Create(box))

        with self.voiceover(
            f"{mark('move')}Med t lik åtte er C punktet elleve, seksten, og C ligger på linja. "
            f"{mark('check')}Sjekk: A-C blir åtte, tolv, og det er minus to ganger A-B. Samme k for begge "
            "koordinatene. Svaret er t lik åtte."
        ):
            self.wait_until_bookmark("move")
            self.play(t.animate.set_value(8), run_time=2)
            c_final.next_to(C(), LEFT, 0.15).add_background_rectangle(color=BG, opacity=0.85, buff=0.04)
            c_name.clear_updaters()
            self.play(FadeOut(c_name), FadeIn(c_final))
            moving.remove(c_name)
            self.wait_until_bookmark("check")
            self.play(Write(check), run_time=1.5)
        self.wait(0.5)
        for m in moving:
            m.clear_updaters()
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        rule = MathTex(RULE, font_size=64).shift(UP * 1.7)
        box = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Parallelle: samme eller motsatt retning", font_size=28),
            Text("2. t > 0 gir samme retning, t < 0 gir motsatt retning", font_size=28),
            Text("3. Finn t fra x, og sjekk at samme t passer for y", font_size=28),
            Text("4. Tre punkter på en linje: AB og AC er parallelle, med felles punkt A", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.55)
        fit(recap, config.frame_width - 1.2)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Kort oppsummert: to vektorer er parallelle når den ene er et tall t ganger den andre. "
            "Positiv t gir samme retning, og negativ t gir motsatt retning. "
            "Finn t fra den ene koordinaten, og sjekk at den samme t-en passer for den andre. "
            "Tre punkter ligger på en rett linje når vektor A-B og vektor A-C er parallelle, med felles punkt A. "
            f"{mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel Lærings "
            "pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(rule))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=3)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)

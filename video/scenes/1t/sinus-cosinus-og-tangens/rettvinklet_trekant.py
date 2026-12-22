"""Rettvinklet trekant · Matematikk 1T · Trigonometri · Sinus, cosinus og tangens.

Content: server/knowledge_base/1t/trigonometri/sinus-cosinus-og-tangens.md, rule «Rettvinklet trekant»
(hypotenus, motstående and hosliggende katet; the ratios depend only on the angle (similar triangles); use:
a side from an angle and a side, an angle from two sides; example: the 6 m ladder at 60°; mistake: swapping
motstående and hosliggende), plus the key point «Sjekk at kalkulatoren står i grader».
Exam task: Eksamen 1T vår 2024 (MAT1021, LK20), del 1, oppgave 1, Utdanningsdirektoratet, PDF page 13.
In the PDF figure the right angle is bottom left, the leg 8 runs up the left side and the leg 6 along the bottom;
u is at the top (between 8 and 10) and v bottom right (between 6 and 10), so 6 is opposite u and 8 opposite v.
The solutions are our own. Every number was checked with sympy: 3² + 4² = 5²; the 3-4-5 angle v = atan(3/4)
≈ 36.87° has sin 3/5, cos 4/5, tan 3/4, and the other angle u = atan(4/3) = 90° − v has tan 4/3; 6-8-10 gives
6/10 = 3/5, 8/10 = 4/5, 6/8 = 3/4; ladder: 6 · sin 60° = 6 · √3/2 = 3√3 ≈ 5.2, 6 · cos 60° = 6 · 1/2 = 3 and
(3√3)² + 3² = 6²; sin v = 4/8 = 1/2 gives v = 30° (third side 4√3); tan⁻¹(3/4) ≈ 36.9°; in radians
sin 60 ≈ −0.305, 6 · sin 60 ≈ −1.83 and sin 30 ≈ −0.988, in degrees sin 30° = 0.5 and 6 · sin 60° ≈ 5.20;
exam: 6² + 8² = 10², tan u = 6/8, tan v = 8/6, 6/8 · 8/6 = 48/48 = 1, atan(6/8) + atan(8/6) = 90°,
and a/b · b/a = 1 for all a, b > 0.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 ./render.sh scenes/1t/sinus-cosinus-og-tangens/rettvinklet_trekant.py RettvinkletTrekant
With voice:            ./render.sh scenes/1t/sinus-cosinus-og-tangens/rettvinklet_trekant.py RettvinkletTrekant
Final:                 ./render.sh scenes/1t/sinus-cosinus-og-tangens/rettvinklet_trekant.py RettvinkletTrekant final
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, FONT, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

TITLE = "Hva er sinus, cosinus og tangens? | 1T matematikk"  # the default «Hva er Rettvinklet trekant?» reads wrong
RULES = [
    r"\sin v = \frac{\text{motstående katet}}{\text{hypotenus}}",
    r"\cos v = \frac{\text{hosliggende katet}}{\text{hypotenus}}",
    r"\tan v = \frac{\text{motstående katet}}{\text{hosliggende katet}}",
]
SQRT27 = 3 * np.sqrt(3)  # the ladder's height: 6 · sin 60°
TOPIC_URL = "enkellaering.no/pensum/1t/trigonometri/sinus-cosinus-og-tangens"
AGENDA = [
    "Hva er sinus, cosinus og tangens?",
    "Finn en side",
    "Finn en vinkel",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def rules_tex(font_size: float, row: bool = False) -> VGroup:
    g = VGroup(*(MathTex(r, font_size=font_size) for r in RULES))
    return g.arrange(RIGHT, buff=0.7) if row else g.arrange(DOWN, aligned_edge=LEFT, buff=0.3)


def outside(m: Mobject, p, q, centre) -> Mobject:
    """Put a side label just outside the side pq, on the far side from the triangle's centre."""
    d = q - p
    n = np.array([-d[1], d[0], 0.0]) / np.linalg.norm(d)
    if np.dot(n, centre - (p + q) / 2) > 0:
        n = -n
    return m.move_to((p + q) / 2 + n * (0.15 + 0.5 * (abs(n[0]) * m.width + abs(n[1]) * m.height)))


def corner(P, A, B, label: str, font_size: float, colour=ACCENT, radius: float = 0.6) -> tuple[Arc, MathTex]:
    """The arc of the (acute) angle at P between PA and PB, and its label on the bisector."""
    a1, a2 = angle_of_vector(A - P), angle_of_vector(B - P)
    span = (a2 - a1) % TAU
    if span > PI:
        a1, span = a2, TAU - span
    arc = Arc(radius=radius, start_angle=a1, angle=span, arc_center=P, color=colour, stroke_width=4)
    lab = MathTex(label, font_size=font_size, color=colour)
    bis = normalize(normalize(A - P) + normalize(B - P))
    return arc, lab.move_to(P + bis * (radius + 0.18 + 0.5 * max(lab.width, lab.height)))


def right_tri(adj: float, opp: float, unit: float = 0.8, labels=("4", "3", "5"), angle: str = "v",
              flip: bool = False, font_size: float = 40, angle2: str | None = None) -> VGroup:
    """A right triangle with the angle at its first corner V (at ORIGIN) and the right angle at R.

    The adjacent leg runs from V along the x-axis (to the left if flip), the opposite leg straight up from R
    to T. labels: MathTex for (adjacent, opposite, hypotenuse). angle2: also mark the other acute angle, at T.
    Parts: .body .adj .opp .hyp .ra .arc .larc .arc2 .larc2 and the labels .ladj .lopp .lhyp.
    """
    d = LEFT if flip else RIGHT
    V, R = ORIGIN, d * adj * unit
    T = R + UP * opp * unit
    centre = (V + R + T) / 3
    g = VGroup()
    g.body = Polygon(V, R, T, stroke_width=0, fill_color=FILL, fill_opacity=0.45)
    g.adj = Line(V, R, color=FG, stroke_width=5)
    g.opp = Line(R, T, color=FG, stroke_width=5)
    g.hyp = Line(V, T, color=FG, stroke_width=5)
    s = 0.24
    g.ra = VMobject(color=FG, stroke_width=3).set_points_as_corners([R - d * s, R - d * s + UP * s, R + UP * s])
    g.arc, g.larc = corner(V, R, T, angle, font_size)
    g.arc2, g.larc2 = corner(T, V, R, angle2, font_size, radius=0.55) if angle2 else (VGroup(), VGroup())
    g.ladj, g.lopp, g.lhyp = (
        outside(MathTex(s_, font_size=font_size), p, q, centre) if s_ else VGroup()
        for s_, p, q in zip(labels, (V, R, V), (R, T, T))
    )
    g.add(g.body, g.adj, g.opp, g.hyp, g.ra, g.arc, g.larc, g.arc2, g.larc2, g.ladj, g.lopp, g.lhyp)
    return g


def points(t: VGroup):
    """V, R, T of a right_tri where it is now (the lines move with it)."""
    return t.adj.get_start(), t.adj.get_end(), t.opp.get_end()


def side_label(t: VGroup, side: str, tex: str, font_size: float = 40, colour=FG) -> MathTex:
    V, R, T = points(t)
    p, q = {"adj": (V, R), "opp": (R, T), "hyp": (V, T)}[side]
    return outside(MathTex(tex, font_size=font_size, color=colour), p, q, (V + R + T) / 3)


def across(t: VGroup, at: str) -> Arrow:
    """An arrow from the angle at V (or at T) straight across the triangle to the side opposite it."""
    V, R, T = points(t)
    start, end = (V, (R + T) / 2) if at == "V" else (T, (V + R) / 2)
    start = start + normalize(end - start) * 1.05  # clear of the angle's label
    return Arrow(start, end, buff=0.3, color=ACCENT, stroke_width=5, max_tip_length_to_length_ratio=0.15)


def ladder_scene(origin, unit: float = 0.85, h_label: str = r"h = \,?") -> VGroup:
    """The 6 m ladder at 60° against a wall: a right triangle with the ladder as its hypotenuse."""
    t = right_tri(3, SQRT27, unit=unit, labels=("", "", r"6\text{ m}"), angle=r"60^\circ", font_size=40).shift(origin)
    V, R, T = points(t)
    t.hyp.set_stroke(width=0)  # the ladder is the hypotenuse
    d = normalize(T - V)
    n = np.array([-d[1], d[0], 0.0]) * 0.13
    length = np.linalg.norm(T - V)
    # each rail runs from the ground to the wall, so neither pokes through them
    rails = VGroup(*(Line(p + d * (V[1] - p[1]) / d[1], p + d * (R[0] - p[0]) / d[0]) for p in (V + n, V - n)))
    rails.set_stroke(FG, 4)
    rungs = VGroup(*(Line(V + d * s + n, V + d * s - n) for s in np.arange(0.4, length - 0.1, 0.42)))
    t.ladder = VGroup(rails, rungs.set_stroke(FG, 3))
    t.wall = Rectangle(width=0.28, height=T[1] - R[1] + 0.7, stroke_color=AXIS, stroke_width=3, fill_color=LINE,
                       fill_opacity=1).next_to(R, RIGHT, 0, aligned_edge=DOWN)
    t.ground = Line(V + LEFT * 0.7, R + RIGHT * 0.28, color=AXIS, stroke_width=5)
    t.lh = MathTex(h_label, font_size=40).next_to(t.wall, RIGHT, 0.2).set_y((R[1] + T[1]) / 2)
    t.add(t.wall, t.ground, t.ladder, t.lh)
    t.ra.set_z_index(1)
    return t


class RettvinkletTrekant(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.find_side()
        self.find_angle()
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

    def steps(self, lines, top: float, left: float, font_size: float = 44, width: float = 7.0) -> VGroup:
        """Write equation lines one under the other, each with its own narration; top is the first line's top edge."""
        stack = VGroup()
        for tex, speech in lines:
            eq = fit(MathTex(tex, font_size=font_size), width)
            if stack:
                eq.next_to(stack, DOWN, 0.4, LEFT)
            else:
                eq.set_y(top, UP).set_x(left, LEFT)
            with self.voiceover(speech):
                self.play(Write(eq), run_time=1.6)
            stack.add(eq)
        return stack

    # --- intro: how high does the ladder reach? then the agenda ---------------------------------

    def intro(self):
        t = ladder_scene(LEFT * 6.0 + DOWN * 2.6)
        title = fit(Text("Sinus, cosinus og tangens", font_size=48, weight=BOLD), 6.4)
        sub = Text("Matematikk 1T · Trigonometri", font_size=26, color=MUTED)
        formula = fit(rules_tex(36), 5.8)
        card = SurroundingRectangle(formula, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, formula)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.4 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(t, right, brand)

        with self.voiceover(
            f"En stige på seks meter står mot en vegg. {mark('ang')}Den danner seksti grader med bakken. "
            f"{mark('q')}Hvor høyt opp på veggen når den? Du kan ikke måle det, men du kan regne det ut. "
            f"{mark('f')}Til det bruker du sinus, cosinus og tangens: forhold mellom sidene i en rettvinklet trekant."
        ):
            self.play(Indicate(t.ladder, color=ACCENT, scale_factor=1.03), run_time=1.2)
            self.wait_until_bookmark("ang")
            self.play(Indicate(VGroup(t.arc, t.larc), color=ACCENT, scale_factor=1.3), run_time=1)
            self.wait_until_bookmark("q")
            self.play(Indicate(t.lh, color=ACCENT, scale_factor=1.4), run_time=1.2)
            self.wait_until_bookmark("f")
            self.play(Circumscribe(card, color=ACCENT, fade_out=True), run_time=1.5)

        # The agenda: times come from the previous render (see enkel/chapters.py).
        names = VGroup(*(Text(item, font_size=30) for item in AGENDA)).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        times = VGroup()
        for name, title_ in zip(names, AGENDA):
            shown = self.chapters.shown(title_)
            time = Text(shown or "–:––", font_size=30, color=ACCENT if shown else LINE).next_to(name, LEFT, 0.45)
            times.add(time.align_to(name[0], DOWN))  # on the baseline: each title starts with a capital
        head = Text("I denne videoen", font_size=28, color=MUTED)
        agenda = fit(VGroup(head, VGroup(times, names)).arrange(DOWN, aligned_edge=LEFT, buff=0.5), 6.3)
        agenda.move_to(RIGHT * 3.6)
        rows = [VGroup(tm, nm) for tm, nm in zip(times, names)]
        with self.voiceover(
            f"I denne videoen ser vi først {mark('r1')}hva sinus, cosinus og tangens er. {mark('r2')}Så bruker vi "
            f"dem til å finne en side, {mark('r3')}og til å finne en vinkel. {mark('r4')}Vi tar de vanligste "
            f"feilene, {mark('r5')}løser en ekte eksamensoppgave, {mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(t, brand)),
                right.animate.move_to(LEFT * 3.5),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva er det: name the sides of the 3-4-5 triangle, the three ratios, similar triangles -------

    def what_it_is(self):
        self.section(1)
        t = right_tri(4, 3, unit=1.0, font_size=44).shift(LEFT * 6.5 + DOWN * 1.6)
        words = VGroup(
            Text("hosliggende katet", font_size=24, color=MUTED).next_to(t.ladj, DOWN, 0.12),
            VGroup(Text("motstående", font_size=24, color=MUTED), Text("katet", font_size=24, color=MUTED))
            .arrange(DOWN, buff=0.08, aligned_edge=LEFT).next_to(t.lopp, RIGHT, 0.2),
            Text("hypotenus", font_size=24, color=MUTED).next_to(t.lhyp, LEFT, 0.2),
        )
        with self.voiceover(
            "Sinus, cosinus og tangens hører til rettvinklede trekanter. "
            f"{mark('hyp')}Den lengste siden ligger rett overfor den rette vinkelen. Den heter hypotenusen, og her er "
            f"den fem. {mark('v')}Så velger du en av de spisse vinklene. Vi kaller den v. {mark('opp')}Kateten rett "
            f"overfor v er motstående katet. Her er den tre. {mark('adj')}Kateten som ligger inntil v, er hosliggende "
            "katet. Her er den fire."
        ):
            self.play(FadeIn(VGroup(t.body, t.adj, t.opp, t.hyp, t.ra)), run_time=1)
            self.wait_until_bookmark("hyp")
            self.play(Indicate(t.ra, color=ACCENT, scale_factor=1.6), run_time=0.8)
            self.play(Indicate(t.hyp, color=ACCENT), FadeIn(t.lhyp), FadeIn(words[2]), run_time=1.2)
            self.wait_until_bookmark("v")
            self.play(Create(t.arc), FadeIn(t.larc))
            self.wait_until_bookmark("opp")
            self.play(Indicate(t.opp, color=ACCENT), FadeIn(t.lopp), FadeIn(words[1]), run_time=1.2)
            self.wait_until_bookmark("adj")
            self.play(Indicate(t.adj, color=ACCENT), FadeIn(t.ladj), FadeIn(words[0]), run_time=1.2)

        x0 = 0.6
        rows = VGroup(*(
            fit(MathTex(left, r"= " + mid, r"= " + num, font_size=40), 6.3)
            for left, mid, num in (
                (r"\sin v", r"\frac{\text{motstående katet}}{\text{hypotenus}}", r"\frac{3}{5}"),
                (r"\cos v", r"\frac{\text{hosliggende katet}}{\text{hypotenus}}", r"\frac{4}{5}"),
                (r"\tan v", r"\frac{\text{motstående katet}}{\text{hosliggende katet}}", r"\frac{3}{4}"),
            )
        )).arrange(DOWN, aligned_edge=LEFT, buff=0.5).set_y(0.3).set_x(x0, LEFT)
        sides = ((t.opp, t.hyp), (t.adj, t.hyp), (t.opp, t.adj))
        with self.voiceover(
            f"Nå kommer forholdene. {mark('sin')}Sinus v er motstående katet delt på hypotenusen: tre femtedeler. "
            f"{mark('cos')}Cosinus v er hosliggende katet delt på hypotenusen: fire femtedeler. {mark('tan')}Og "
            "tangens v er motstående katet delt på hosliggende katet: tre fjerdedeler."
        ):
            for row, key, (top, bottom) in zip(rows, ("sin", "cos", "tan"), sides):
                self.wait_until_bookmark(key)
                self.play(Write(row[:2]), Indicate(top, color=ACCENT), run_time=1.4)
                self.play(Write(row[2]), Indicate(bottom, color=ACCENT), run_time=1.0)
        self.clear()

        self.heading(1)
        small = right_tri(4, 3, unit=0.55, font_size=36).shift(LEFT * 6.6 + DOWN * 1.9)
        big = right_tri(4, 3, unit=1.1, labels=("8", "6", "10"), font_size=40).shift(LEFT * 4.0 + DOWN * 1.9)
        eqs = VGroup(
            MathTex(r"\sin v = \frac{3}{5} = \frac{6}{10}", font_size=48),
            MathTex(r"\tan v = \frac{3}{4} = \frac{6}{8}", font_size=48),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.55).set_y(0.6).set_x(1.4, LEFT)
        same = Text("Samme vinkel, samme forhold", font_size=30, color=ACCENT).next_to(eqs, DOWN, 0.7, LEFT)
        with self.voiceover(
            f"{mark('big')}Gjør trekanten dobbelt så stor, med den samme vinkelen v. Da blir sidene seks, åtte og ti. "
            f"{mark('ratio')}Sinus v er seks tideler, og det er fortsatt tre femtedeler. Tangens v er seks "
            f"åttendeler, altså tre fjerdedeler. {mark('same')}Forholdene avhenger bare av vinkelen, ikke av hvor "
            "stor trekanten er. Derfor kan kalkulatoren gi deg sinus til en vinkel uten å kjenne trekanten din."
        ):
            self.play(FadeIn(small), run_time=0.8)
            self.wait_until_bookmark("big")
            self.play(ReplacementTransform(small.copy(), big), run_time=1.6)
            self.wait_until_bookmark("ratio")
            self.play(Write(eqs[0]), Indicate(VGroup(big.opp, big.hyp), color=ACCENT), run_time=1.5)
            self.play(Write(eqs[1]), run_time=1.5)
            self.wait_until_bookmark("same")
            self.play(FadeIn(same, shift=UP * 0.15), Indicate(small.arc, color=ACCENT, scale_factor=1.5),
                      Indicate(big.arc, color=ACCENT, scale_factor=1.5))
        self.clear()

    # --- 2 · finn en side: the ladder's height (sin) and its foot (cos) ----------------------------

    def find_side(self):
        self.section(2)
        t = ladder_scene(LEFT * 6.3 + DOWN * 2.7, h_label="h")
        with self.voiceover(
            f"Tilbake til stigen. {mark('known')}Du kjenner hypotenusen, stigen på seks meter, og vinkelen mot "
            f"bakken, seksti grader. {mark('h')}Høyden h står rett overfor vinkelen, så den er motstående katet. "
            f"{mark('which')}Motstående katet og hypotenus: det er sinus."
        ):
            self.play(FadeIn(t, shift=UP * 0.2), run_time=1.2)
            self.wait_until_bookmark("known")
            self.play(Indicate(VGroup(t.ladder, t.lhyp), color=ACCENT, scale_factor=1.03),
                      Indicate(VGroup(t.arc, t.larc), color=ACCENT, scale_factor=1.3), run_time=1.4)
            self.wait_until_bookmark("h")
            self.play(Indicate(VGroup(t.opp, t.lh), color=ACCENT), run_time=1.2)

        x0 = -0.8
        stack = self.steps(
            [
                (r"\sin 60^\circ = \frac{h}{6}", "Sinus til seksti grader er h delt på seks."),
                (r"h = 6 \cdot \sin 60^\circ", "Gang med seks på begge sider."),
                (r"h = 6 \cdot \frac{\sqrt{3}}{2} = 3\sqrt{3} \approx 5{,}2",
                 "Sinus til seksti grader er kvadratroten av tre, delt på to. Seks ganger det er tre ganger "
                 "kvadratroten av tre, omtrent fem komma to."),
            ],
            top=2.4, left=x0, width=7.6,
        )
        box = SurroundingRectangle(stack[-1], color=ACCENT, buff=0.15, corner_radius=0.06)
        new_h = MathTex(r"h \approx 5{,}2\text{ m}", font_size=40).move_to(t.lh, aligned_edge=LEFT)
        with self.voiceover(f"{mark('ans')}Stigen når omtrent fem komma to meter opp på veggen."):
            self.wait_until_bookmark("ans")
            self.play(Create(box))
            self.play(Transform(t.lh, new_h))

        x_lab = side_label(t, "adj", "x")
        with self.voiceover(
            f"{mark('fade')}Hvor langt fra veggen står foten av stigen? {mark('x')}Den avstanden ligger inntil "
            f"vinkelen, så den er hosliggende katet. {mark('which')}Hosliggende katet og hypotenus: det er cosinus."
        ):
            self.play(FadeOut(VGroup(stack, box)))
            self.wait_until_bookmark("x")
            self.play(Indicate(t.adj, color=ACCENT), FadeIn(x_lab), run_time=1.2)
        stack2 = self.steps(
            [
                (r"\cos 60^\circ = \frac{x}{6}", "Cosinus til seksti grader er x delt på seks."),
                (r"x = 6 \cdot \cos 60^\circ = 6 \cdot \frac{1}{2} = 3",
                 "Cosinus til seksti grader er en halv, så x er seks ganger en halv. Det er tre."),
            ],
            top=2.4, left=x0, width=7.6,
        )
        box2 = SurroundingRectangle(stack2[-1], color=ACCENT, buff=0.15, corner_radius=0.06)
        tip = VGroup(Text("Finn de to sidene du har med å gjøre,", font_size=28, color=MUTED),
                     Text("og velg sin, cos eller tan som bruker akkurat dem", font_size=28, color=MUTED))
        fit(tip.arrange(DOWN, aligned_edge=LEFT, buff=0.15), 7.2).next_to(box2, DOWN, 1.5).set_x(x0, LEFT)
        new_x = side_label(t, "adj", r"x = 3\text{ m}")
        with self.voiceover(
            f"{mark('ans')}Foten står tre meter fra veggen. {mark('tip')}Slik er oppskriften: finn de to sidene du "
            "har med å gjøre, den du kjenner og den du leter etter. Velg den av de tre som bruker akkurat dem."
        ):
            self.wait_until_bookmark("ans")
            self.play(Create(box2), Transform(x_lab, new_x))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip, shift=UP * 0.15))
        self.clear()

    # --- 3 · finn en vinkel: sin v = 1/2 exactly, then tan⁻¹ on the calculator --------------------------

    def find_angle(self):
        self.section(3)
        left = right_tri(4 * np.sqrt(3), 4, unit=0.55, labels=("", "4", "8"), font_size=40)
        left.shift(LEFT * 6.3 + UP * 0.35)
        right = right_tri(4, 3, unit=0.75, labels=("4", "3", ""), font_size=40).shift(RIGHT * 1.0 + UP * 0.35)
        eq1 = VGroup(MathTex(r"\sin v = \frac{4}{8} = \frac{1}{2}", font_size=46),
                     MathTex(r"v = 30^\circ", font_size=46)).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        eq1.set_y(-0.55, UP).set_x(-6.3, LEFT)
        eq2 = VGroup(MathTex(r"\tan v = \frac{3}{4}", font_size=46),
                     MathTex(r"v = \tan^{-1}\left(\frac{3}{4}\right) \approx 36{,}9^\circ", font_size=46))
        eq2.arrange(DOWN, aligned_edge=LEFT, buff=0.4).set_y(-0.55, UP).set_x(1.0, LEFT)
        box1 = SurroundingRectangle(eq1[1], color=ACCENT, buff=0.15, corner_radius=0.06)
        box2 = SurroundingRectangle(eq2[1], color=ACCENT, buff=0.15, corner_radius=0.06)
        tag1 = Text("eksakt verdi", font_size=26, color=MUTED).next_to(box1, RIGHT, 0.3)
        tag2 = Text("kalkulator", font_size=26, color=MUTED).next_to(box2, DOWN, 0.25, LEFT)
        with self.voiceover(
            "Du kan også gå andre veien: kjenner du to sider, finner du vinkelen. "
            f"{mark('t1')}Her er motstående katet fire, og hypotenusen er åtte. {mark('s1')}Sinus v er fire "
            f"åttendeler, altså en halv. {mark('v1')}Og hvilken vinkel har sinus lik en halv? Tretti grader. Den "
            "eksakte verdien skal du kunne på del én, uten kalkulator."
        ):
            self.wait_until_bookmark("t1")
            self.play(FadeIn(left, shift=UP * 0.2), run_time=1.2)
            self.wait_until_bookmark("s1")
            self.play(Write(eq1[0]), Indicate(VGroup(left.opp, left.hyp), color=ACCENT), run_time=1.5)
            self.wait_until_bookmark("v1")
            self.play(Write(eq1[1]))
            self.play(Create(box1), FadeIn(tag1))
        with self.voiceover(
            f"{mark('t2')}I trekanten fra starten kjenner vi katetene tre og fire. {mark('s2')}To kateter: da er "
            f"det tangens, tre fjerdedeler. {mark('v2')}Det er ingen eksakt verdi du kan utenat, så du bruker "
            "kalkulatoren baklengs, med invers tangens. Den står ofte som tan i minus første. Vinkelen v er omtrent "
            "trettiseks komma ni grader."
        ):
            self.wait_until_bookmark("t2")
            self.play(FadeIn(right, shift=UP * 0.2), run_time=1.2)
            self.wait_until_bookmark("s2")
            self.play(Write(eq2[0]), Indicate(VGroup(right.opp, right.adj), color=ACCENT), run_time=1.5)
            self.wait_until_bookmark("v2")
            self.play(Write(eq2[1]), run_time=1.8)
            self.play(Create(box2), FadeIn(tag2))
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        t = right_tri(4, 3, unit=0.95, font_size=40, angle2="u").shift(LEFT * 6.3 + DOWN * 1.9)
        from_v, from_u = across(t, "V"), across(t, "T")
        x0 = 0.6
        tan_v = MathTex(r"\tan v = \frac{3}{4}", font_size=48)
        wrong = MathTex(r"\tan u = \frac{3}{4}", font_size=48, color=RED)
        right = MathTex(r"\tan u = \frac{4}{3}", font_size=48, color=GREEN)
        tip = VGroup(Text("Motstående katet avhenger av", font_size=28, color=MUTED),
                     Text("hvilken vinkel du står i", font_size=28, color=MUTED))
        tip.arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        VGroup(tan_v, wrong, right, tip).arrange(DOWN, aligned_edge=LEFT, buff=0.5).set_y(0.0).set_x(x0, LEFT)
        with self.voiceover(
            f"Den vanligste feilen er å bytte om motstående og hosliggende katet. {mark('v')}Fra vinkel v ligger "
            f"tre rett overfor, så tangens v er tre fjerdedeler. {mark('u')}Men trekanten har en spiss vinkel til, u, "
            f"oppe til høyre. {mark('wrong')}Det er fristende å skrive at tangens u også er tre fjerdedeler."
        ):
            self.play(FadeIn(VGroup(t.body, t.adj, t.opp, t.hyp, t.ra, t.ladj, t.lopp, t.lhyp, t.arc, t.larc)))
            self.wait_until_bookmark("v")
            self.play(GrowArrow(from_v), Indicate(VGroup(t.opp, t.lopp), color=ACCENT), run_time=1.2)
            self.play(Write(tan_v))
            self.wait_until_bookmark("u")
            self.play(FadeOut(from_v), Create(t.arc2), FadeIn(t.larc2))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong))
        with self.voiceover(
            f"{mark('look')}Men stå i u og se over trekanten. Rett overfor u ligger kateten fire. {mark('right')}Så "
            f"tangens u er fire tredjedeler. {mark('tip')}Hvilken katet som er motstående, avhenger av hvilken vinkel "
            "du står i. Bare hypotenusen er den samme fra begge."
        ):
            self.wait_until_bookmark("look")
            self.play(GrowArrow(from_u), Indicate(VGroup(t.adj, t.ladj), color=ACCENT), run_time=1.2)
            self.wait_until_bookmark("right")
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.play(Write(right))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

        self.hypotenuse_mistake()
        self.radians_mistake()

    def hypotenuse_mistake(self):
        """The second mistake: the hypotenuse in tan, with the 3-4-5 numbers."""
        self.heading(4)
        t = right_tri(4, 3, unit=0.8, font_size=40).shift(LEFT * 6.3 + DOWN * 1.2)
        wrong = VGroup(MathTex(r"\tan v = \frac{3}{5}", font_size=48, color=RED),
                       Text("det er sin v", font_size=28, color=RED)).arrange(RIGHT, buff=0.5)
        right = MathTex(r"\tan v = \frac{3}{4}", font_size=48, color=GREEN)
        tip = VGroup(Text("Tangens bruker bare de to katetene", font_size=28, color=MUTED),
                     Text("Hypotenusen er bare med i sin og cos", font_size=28, color=MUTED))
        tip.arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        VGroup(wrong, right, tip).arrange(DOWN, aligned_edge=LEFT, buff=0.6).set_y(0.0).set_x(0.6, LEFT)
        with self.voiceover(
            f"Den andre feilen er å ta med hypotenusen i tangens. {mark('wrong')}Tangens v er ikke tre femtedeler. "
            f"Tre femtedeler er sinus v. {mark('right')}Tangens er motstående delt på hosliggende, de to katetene: "
            f"tre fjerdedeler. {mark('tip')}Hypotenusen er bare med i sinus og cosinus."
        ):
            self.play(FadeIn(t), run_time=0.8)
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong[0]), Indicate(VGroup(t.hyp, t.lhyp), color=RED), run_time=1.4)
            self.play(Create(Cross(wrong[0], stroke_color=RED, stroke_width=5)), FadeIn(wrong[1]))
            self.wait_until_bookmark("right")
            self.play(Write(right), Indicate(VGroup(t.opp, t.lopp), color=GREEN),
                      Indicate(VGroup(t.adj, t.ladj), color=GREEN), run_time=1.4)
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

    def radians_mistake(self):
        """The third mistake: the calculator in radians, with the ladder."""
        self.heading(4)
        t = ladder_scene(LEFT * 6.3 + DOWN * 2.7, unit=0.7, h_label="h")
        x0 = -1.6
        wrong = VGroup(MathTex(r"6 \cdot \sin 60 \approx -1{,}83", font_size=48, color=RED),
                       Text("i radianer", font_size=28, color=RED)).arrange(RIGHT, buff=0.5)
        right = VGroup(MathTex(r"6 \cdot \sin 60^\circ \approx 5{,}2", font_size=48, color=GREEN),
                       Text("i grader", font_size=28, color=GREEN)).arrange(RIGHT, buff=0.5)
        test = MathTex(r"\text{Test: } \sin 30 = 0{,}5 \text{ i grader, men } -0{,}988 \text{ i radianer}",
                       font_size=36, color=MUTED)
        gg = VGroup(Text("I GeoGebra:", font_size=28, color=MUTED), Text("sin(30°)", font=FONT, font_size=30))
        gg.arrange(RIGHT, buff=0.3)
        col = VGroup(wrong, right, test, gg).arrange(DOWN, aligned_edge=LEFT, buff=0.6)
        fit(col, 7.9)
        col.set_y(0.2).set_x(x0, LEFT)
        with self.voiceover(
            f"Den tredje feilen skjer på kalkulatoren. {mark('wrong')}Regn ut høyden på stigen igjen, seks ganger "
            "sinus til seksti. Står kalkulatoren i radianer, får du omtrent minus én komma åtte tre. "
            f"{mark('neg')}En negativ høyde passer ikke med figuren. {mark('why')}Kalkulatoren har tolket seksti som "
            f"seksti radianer, en helt annen vinkel. {mark('right')}I grader får du fem komma to, som før."
        ):
            self.play(FadeIn(t), run_time=0.8)
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong[0]), run_time=1.6)
            self.wait_until_bookmark("neg")
            self.play(Indicate(VGroup(t.opp, t.lh), color=RED), run_time=1.2)
            self.wait_until_bookmark("why")
            self.play(FadeIn(wrong[1]), Create(Cross(wrong[0], stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right), run_time=1.4)
        with self.voiceover(
            f"{mark('test')}Sjekk innstillingen med sinus til tretti. Får du null komma fem, står den i grader. "
            f"{mark('gg')}I GeoGebra skriver du gradtegnet, "
            "sinus av tretti grader. Uten gradtegnet regner GeoGebra i radianer."
        ):
            self.wait_until_bookmark("test")
            self.play(FadeIn(test), run_time=1)
            self.wait_until_bookmark("gg")
            self.play(FadeIn(gg))
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen 1T vår 2024 · Del 1 · Oppgave 1", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        fig = right_tri(6, 8, unit=0.2, labels=("6", "8", "10"), angle="v", angle2="u", flip=True, font_size=28)
        for arc in (fig.arc, fig.arc2):
            arc.set_stroke(width=3)
        claim = VGroup(Text("Tom har arbeidet med trekanten ovenfor og påstår at", font_size=30),
                       MathTex(r"\tan u \cdot \tan v = 1", font_size=40)).arrange(RIGHT, buff=0.25)
        # MarkupText for the italic u and v, as in the PDF
        text = VGroup(
            claim,
            Text("a)  Vis at Tom har rett.", font_size=30),
            MarkupText("b)  Avgjør om påstanden stemmer for alle rettvinklede trekanter med to spisse", font=FONT,
                       font_size=30, color=FG),
            MarkupText("vinkler <i>u</i> og <i>v</i>.", font=FONT, font_size=30, color=FG),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        text[3].shift(RIGHT * 0.5)
        fit(text, 11.6)
        task = VGroup(fig, text).arrange(DOWN, buff=0.5)
        frame = SurroundingRectangle(task, color=LINE, buff=0.35, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.4)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra del én av 1T-eksamen våren 2024. Del én er uten hjelpemidler. "
            f"{mark('task')}Tom har arbeidet med trekanten ovenfor, og påstår at tangens u ganger tangens v er lik én. "
            f"{mark('a')}a: Vis at Tom har rett. {mark('b')}b: Avgjør om påstanden stemmer for alle rettvinklede "
            "trekanter med to spisse vinkler u og v. Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), FadeIn(fig), Write(text[0]), run_time=2)
            self.wait_until_bookmark("a")
            self.play(FadeIn(text[1]))
            self.wait_until_bookmark("b")
            self.play(FadeIn(text[2:]))
        self.wait(1)
        self.clear()

        self.heading(5)
        t = right_tri(6, 8, unit=0.5, labels=("6", "8", "10"), angle="v", angle2="u", flip=True, font_size=40)
        t.shift(LEFT * 2.9 + DOWN * 2.5)
        from_u, from_v = across(t, "T"), across(t, "V")
        a_lab = Text("a)", font_size=32, color=ACCENT).move_to(UP * 2.25).set_x(-0.6, LEFT)
        with self.voiceover(
            f"Start med a, og vinkelen u øverst. {mark('u')}Rett overfor u ligger kateten seks, og inntil u ligger "
            f"åtte. {mark('v')}Fra v, nede til høyre, er det omvendt. Åtte ligger rett overfor, og seks ligger inntil."
        ):
            self.play(FadeIn(t, shift=UP * 0.2), FadeIn(a_lab), run_time=1.2)
            self.wait_until_bookmark("u")
            self.play(GrowArrow(from_u), Indicate(VGroup(t.adj, t.ladj), color=ACCENT), run_time=1.2)
            self.wait_until_bookmark("v")
            self.play(FadeOut(from_u), GrowArrow(from_v), Indicate(VGroup(t.opp, t.lopp), color=ACCENT), run_time=1.2)
        stack = self.steps(
            [
                (r"\tan u = \frac{6}{8} \qquad \tan v = \frac{8}{6}",
                 "Så tangens u er seks åttendeler, og tangens v er åtte sjettedeler."),
                (r"\tan u \cdot \tan v = \frac{6}{8} \cdot \frac{8}{6} = \frac{48}{48} = 1",
                 "Gang dem sammen. Seks åttendeler ganger åtte sjettedeler er førtiåtte førtiåttendeler, altså én."),
            ],
            top=a_lab.get_bottom()[1] - 0.35, left=-0.6, width=7.2,
        )
        box = SurroundingRectangle(stack[-1], color=ACCENT, buff=0.15, corner_radius=0.06)
        ok = Text("Tom har rett", font_size=30, color=ACCENT).next_to(box, DOWN, 0.4, LEFT)
        with self.voiceover(f"{mark('ok')}Tom har rett."):
            self.wait_until_bookmark("ok")
            self.play(Create(box), FadeIn(ok), FadeOut(from_v))
        self.clear()

        self.heading(5)
        g = right_tri(5, 7.5, unit=0.55, labels=("a", "b", ""), angle="v", angle2="u", flip=True, font_size=40)
        g.shift(LEFT * 3.0 + DOWN * 2.5)
        b_lab = Text("b)", font_size=32, color=ACCENT).move_to(UP * 2.25).set_x(-0.6, LEFT)
        with self.voiceover(
            f"{mark('gen')}Så b: gjelder det for alle rettvinklede trekanter? Ta en hvilken som helst, og kall "
            f"kateten rett overfor u for a, {mark('b')}og kateten rett overfor v for b."
        ):
            self.play(FadeIn(VGroup(g.body, g.adj, g.opp, g.hyp, g.ra, g.arc, g.larc, g.arc2, g.larc2)), FadeIn(b_lab))
            self.wait_until_bookmark("gen")
            self.play(Indicate(g.adj, color=ACCENT), FadeIn(g.ladj), run_time=1.2)
            self.wait_until_bookmark("b")
            self.play(Indicate(g.opp, color=ACCENT), FadeIn(g.lopp), run_time=1.2)
        stack = self.steps(
            [
                (r"\tan u = \frac{a}{b} \qquad \tan v = \frac{b}{a}",
                 "Da er tangens u lik a delt på b. Fra v er det motsatt: tangens v er b delt på a."),
                (r"\tan u \cdot \tan v = \frac{a}{b} \cdot \frac{b}{a} = \frac{a \cdot b}{b \cdot a} = 1",
                 "Gang dem sammen. Både a og b står i telleren og i nevneren, så brøken er én."),
            ],
            top=b_lab.get_bottom()[1] - 0.35, left=-0.6, width=7.2,
        )
        box = SurroundingRectangle(stack[-1], color=ACCENT, buff=0.15, corner_radius=0.06)
        why = VGroup(Text("Påstanden stemmer for alle rettvinklede trekanter.", font_size=28, color=ACCENT),
                     Text("Motstående katet til u er hosliggende katet til v.", font_size=26, color=MUTED))
        fit(why.arrange(DOWN, aligned_edge=LEFT, buff=0.2), 7.2).next_to(box, DOWN, 0.5, LEFT)
        with self.voiceover(
            f"{mark('yes')}Påstanden stemmer for alle rettvinklede trekanter. {mark('why')}Det er fordi motstående "
            "katet til u er hosliggende katet til v, og omvendt."
        ):
            self.wait_until_bookmark("yes")
            self.play(Create(box), FadeIn(why[0]))
            self.wait_until_bookmark("why")
            self.play(FadeIn(why[1]))
        self.wait(0.5)
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        f = fit(rules_tex(36, row=True), config.frame_width - 1.2).shift(UP * 1.75)
        box = SurroundingRectangle(f, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Hypotenusen står rett overfor den rette vinkelen", font_size=28),
            Text("2. Motstående og hosliggende avhenger av vinkelen du står i", font_size=28),
            Text("3. En vinkel og en side gir en ny side", font_size=28),
            Text("4. To sider gir vinkelen, eksakt eller med kalkulatoren", font_size=28),
            Text("5. Still kalkulatoren på grader", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.5)
        fit(recap, config.frame_width - 1.5)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        fit(more, config.frame_width - 1.0)
        with self.voiceover(
            f"Kort oppsummert: Sinus og cosinus er en katet delt på hypotenusen, og tangens er katet delt på katet. "
            f"{mark('r1')}Hypotenusen står rett overfor den "
            f"rette vinkelen. {mark('r2')}Hvilken katet som er motstående, avhenger av vinkelen du står i. "
            f"{mark('r3')}Med en vinkel og en side finner du en ny side, {mark('r4')}og med to sider finner du "
            f"vinkelen. {mark('r5')}Og still kalkulatoren på grader. {mark('more')}Vil du øve mer, finner du oppgaver "
            "med hint og løsningsforslag på Enkel Lærings pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(f), run_time=2)
            for i, row in enumerate(recap, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=RIGHT * 0.2), run_time=0.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)

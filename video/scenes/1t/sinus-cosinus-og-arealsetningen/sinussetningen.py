"""Sinussetningen · Matematikk 1T · Trigonometri · Sinus-, cosinus- og arealsetningen.

Content: server/knowledge_base/1t/trigonometri/sinus-cosinus-og-arealsetningen.md, rule «Sinussetningen»,
and the two-angle case from sammensatte-problemer.md («To mulige vinkler med sinussetningen»).
Exam task: Eksamen 1T vår 2025 (MAT1021, LK20), del 2, oppgave 3, Utdanningsdirektoratet, PDF page 18 (bokmål).
The solutions are our own. Every number was checked with sympy: A = 30°, B = 45°, a = 4 gives b = 4√2 ≈ 5,66;
the wrong pairing gives 2√2 ≈ 2,83; sin B = √2/2 gives 45° or 135° (30° + 135° = 165°, C = 15°);
sin A = 1/2 gives 30° or 150° (150° + 45° = 195°); the tolvkant: 3r² = 120, r = 2√10, d = 4√10,
sin 75° = (√6 + √2)/4, s = √10/sin 75° = 2√15 − 2√5, omkrets 24(√15 − √5) = 24√(20 − 10√3) ≈ 39,3 < πd ≈ 39,7.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/1t/sinus-cosinus-og-arealsetningen/sinussetningen.py Sinussetningen
With voice:            uv run manim -ql scenes/1t/sinus-cosinus-og-arealsetningen/sinussetningen.py Sinussetningen
Final:                 uv run manim -qh scenes/1t/sinus-cosinus-og-arealsetningen/sinussetningen.py Sinussetningen
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

RULE = (r"\frac{a}{\sin A}", "=", r"\frac{b}{\sin B}", "=", r"\frac{c}{\sin C}")
FLIPPED = (r"\frac{\sin A}{a}", "=", r"\frac{\sin B}{b}", "=", r"\frac{\sin C}{c}")
PAIR = (ACCENT, FG, AXIS)  # side a and angle A share a colour, b and B the next, c and C the last
TOPIC_URL = "enkellaering.no/pensum/1t/trigonometri/sinus-cosinus-og-arealsetningen"
AGENDA = [
    "Hva er sinussetningen?",
    "Finne en side",
    "Finne en vinkel",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]
# The example triangle, used all through: A = 30°, B = 45°, C = 105°, a = 4, b = 4√2, c = 2√6 + 2√2.
R6, R2 = 6**0.5, 2**0.5
EXAMPLE = (ORIGIN, np.array([2 * R6 + 2 * R2, 0, 0]), np.array([2 * R6, 2 * R2, 0]))
# The same A and C, with B where a = 4 also reaches the baseline on the near side (B = 135°).
NEAR_B = np.array([2 * R6 - 2 * R2, 0, 0])


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def rule_tex(tex=RULE, font_size=48) -> MathTex:
    t = MathTex(*tex, font_size=font_size)
    for i, color in zip(range(0, len(t), 2), PAIR):
        t[i].set_color(color)
    return t


def placed(points, scale: float, center) -> list:
    """The points scaled, with their bounding box centred on center."""
    pts = [np.array(p, dtype=float) * scale for p in points]
    lo, hi = np.min(pts, axis=0), np.max(pts, axis=0)
    return [p + np.array(center, dtype=float) - (lo + hi) / 2 for p in pts]


def unit(v):
    return v / np.linalg.norm(v)


def outside(m: Mobject, anchor, direction, gap: float) -> Mobject:
    """Put m just past anchor in direction (a unit vector), whatever m's size."""
    half = abs(direction[0]) * m.width / 2 + abs(direction[1]) * m.height / 2
    return m.move_to(anchor + direction * (gap + half))


def corner(P, Q, R, color, radius=0.45) -> VGroup:
    """The angle mark at P between PQ and PR: a light sector under an arc."""
    a1 = np.arctan2(Q[1] - P[1], Q[0] - P[0])
    a2 = np.arctan2(R[1] - P[1], R[0] - P[0])
    d = (a2 - a1 + PI) % TAU - PI
    return VGroup(
        Sector(radius=radius, start_angle=a1, angle=d, arc_center=P, color=color, fill_opacity=0.2),
        Arc(radius=radius, start_angle=a1, angle=d, arc_center=P, color=color, stroke_width=4),
    )


class Tri(VGroup):
    """A triangle where corner i and the side opposite it share colors[i].

    letters/lengths/degrees are LaTeX (or None): vertex names, side labels, angle labels.
    """

    def __init__(self, pts, letters=("A", "B", "C"), lengths=(None,) * 3, degrees=(None,) * 3,
                 colors=PAIR, radius=0.45, font_size=34, **kwargs):
        super().__init__(**kwargs)
        centre = sum(pts) / 3
        self.edges, self.marks, self.letters, self.lengths, self.degrees = [], [], [], [], []
        for i in range(3):
            P, Q, R = pts[i], pts[(i + 1) % 3], pts[(i + 2) % 3]
            col = colors[i]
            bis = unit(unit(Q - P) + unit(R - P))
            mid = (Q + R) / 2
            n = unit(np.array([Q[1] - R[1], R[0] - Q[0], 0]))
            n = n if np.dot(n, mid - centre) > 0 else -n
            self.edges.append(Line(Q, R, color=col, stroke_width=5))
            self.marks.append(corner(P, Q, R, col, radius))
            self.letters.append(outside(MathTex(letters[i], font_size=font_size, color=col), P, -bis, 0.12)
                                if letters[i] else VGroup())
            self.lengths.append(outside(MathTex(lengths[i], font_size=font_size, color=col), mid, n, 0.12)
                                if lengths[i] else VGroup())
            self.degrees.append(outside(MathTex(degrees[i], font_size=font_size * 0.8, color=col),
                                        P + bis * radius, bis, 0.08) if degrees[i] else VGroup())
        self.add(*self.marks, *self.edges, *self.letters, *self.lengths, *self.degrees)

    def pair(self, i: int) -> VGroup:
        return VGroup(self.edges[i], self.marks[i], self.letters[i], self.lengths[i], self.degrees[i])


def dodecagon(radius: float, center) -> VGroup:
    """The exam figure: a regular 12-gon in its circle, spokes to every corner, 30° marked."""
    c = np.array(center, dtype=float)
    v = [c + radius * np.array([np.cos(k * PI / 6), np.sin(k * PI / 6), 0]) for k in range(12)]
    circle = Circle(radius=radius, color=AXIS, stroke_width=1.5).move_to(c)
    poly = Polygon(*v, color=FG, stroke_width=3, fill_color=FILL, fill_opacity=0.55)
    spokes = VGroup(*(Line(c, p, color=AXIS, stroke_width=1.5) for p in v))
    arc = Arc(radius=radius * 0.28, start_angle=0, angle=PI / 6, arc_center=c, color=FG, stroke_width=2)
    deg = MathTex(r"30^\circ", font_size=26).move_to(c + radius * 0.45 * np.array([np.cos(PI / 12), np.sin(PI / 12), 0]))
    g = VGroup(poly, spokes, circle, arc, deg)
    g.corners, g.center_point, g.deg = v, c, VGroup(arc, deg)
    return g


class Sinussetningen(VoiceoverScene):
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

    def example(self, scale, center, lengths=(r"a = 4", None, None), degrees=(r"30^\circ", r"45^\circ", None),
                letters=("A", "B", "C"), font_size=34) -> Tri:
        return Tri(placed(EXAMPLE, scale, center), letters, lengths, degrees, font_size=font_size)

    # --- intro: a triangle with a missing side, then the agenda ---------------------------------

    def intro(self):
        tri = self.example(0.72, LEFT * 3.5 + DOWN * 0.2, lengths=(r"a = 4", r"b = \,?", None))
        title = fit(Text("Sinussetningen", font_size=72, weight=BOLD), 6.2)
        sub = Text("Matematikk 1T · Trigonometri", font_size=26, color=MUTED)
        formula = rule_tex(font_size=46)
        card = SurroundingRectangle(formula, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, formula)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(tri, right, brand)

        with self.voiceover(
            f"Her er en trekant uten rett vinkel. {mark('a')}Vinkel A er tretti grader, og siden a, rett overfor "
            f"den, er fire. {mark('b')}Vinkel B er førtifem grader. {mark('q')}Hvor lang er siden b? "
            "Uten en rett vinkel hjelper ikke sinus, cosinus og tangens slik du kjenner dem. "
            f"{mark('f')}Men sinussetningen gjør det. Og den virker i alle trekanter."
        ):
            self.wait_until_bookmark("a")
            self.play(Indicate(tri.pair(0), color=ACCENT, scale_factor=1.08), run_time=1.2)
            self.wait_until_bookmark("b")
            self.play(Indicate(tri.marks[1], color=ACCENT), Indicate(tri.degrees[1], color=ACCENT), run_time=1)
            self.wait_until_bookmark("q")
            self.play(Circumscribe(tri.lengths[1], color=ACCENT, fade_out=True), run_time=1.2)
            self.wait_until_bookmark("f")
            self.play(Circumscribe(card, color=ACCENT, fade_out=True), run_time=1.5)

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
            f"I denne videoen ser vi først {mark('r1')}hva sinussetningen sier. {mark('r2')}Så bruker vi den til "
            f"å finne en side, {mark('r3')}og deretter en vinkel. {mark('r4')}Vi tar de vanligste feilene, også "
            f"den der det finnes to svar. {mark('r5')}Så løser vi en ekte eksamensoppgave, "
            f"{mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(tri, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva er det ----------------------------------------------------------------------

    def what_it_is(self):
        self.section(1)
        tri = self.example(0.68, LEFT * 3.6 + DOWN * 0.1, lengths=("a", "b", "c"), degrees=(None,) * 3)
        with self.voiceover(
            "I en trekant står hver side rett overfor en vinkel. "
            f"{mark('a')}Siden a står overfor vinkel A. {mark('b')}Siden b står overfor vinkel B, "
            f"{mark('c')}og c står overfor C. Derfor har de samme bokstav: liten for siden, stor for vinkelen."
        ):
            self.play(Create(VGroup(*tri.edges)), run_time=1.2)
            self.play(FadeIn(VGroup(*tri.letters)), run_time=0.6)
            for i, key in enumerate("abc"):
                self.wait_until_bookmark(key)
                self.play(FadeIn(tri.marks[i]), FadeIn(tri.lengths[i], shift=DOWN * 0.1), run_time=0.5)
                self.play(Indicate(tri.pair(i), color=PAIR[i], scale_factor=1.06), run_time=0.9)

        f = rule_tex(font_size=52).move_to(RIGHT * 3.4 + UP * 1.4)
        same = Text("samme tall for alle tre parene", font_size=26, color=MUTED).next_to(f, DOWN, 0.4)
        with self.voiceover(
            f"{mark('rule')}Sinussetningen sier at a delt på sinus A er lik b delt på sinus B, som igjen er lik "
            f"c delt på sinus C. {mark('same')}Med andre ord: Deler du en side på sinus til vinkelen rett overfor, "
            "får du det samme tallet for alle tre parene."
        ):
            self.wait_until_bookmark("rule")
            for i in (0, 2, 4):
                self.play(Write(f[i] if i == 0 else VGroup(f[i - 1], f[i])), run_time=0.9)
            self.wait_until_bookmark("same")
            self.play(FadeIn(same, shift=UP * 0.1))

        flipped = rule_tex(FLIPPED, font_size=44).next_to(same, DOWN, 0.55)
        tip = VGroup(
            Text("Sett det du leter etter øverst:", font_size=26, color=MUTED),
            Text("side øverst for en side, sinus øverst for en vinkel", font_size=26, color=MUTED),
        ).arrange(DOWN, buff=0.12).next_to(flipped, DOWN, 0.45)
        fit(tip, 6.4)
        with self.voiceover(
            f"{mark('flip')}Du kan også snu alle brøkene, med sinus øverst. Det er den samme setningen. "
            f"{mark('tip')}Tipset er å sette det du leter etter øverst. Da blir regningen kortest."
        ):
            self.wait_until_bookmark("flip")
            self.play(FadeIn(flipped, shift=DOWN * 0.15))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))

        need = VGroup(
            Text("Du trenger:", font_size=28, color=MUTED),
            Text("• ett helt par: en side og vinkelen rett overfor", font_size=26),
            Text("• én side eller vinkel til", font_size=26),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        fit(need, 6.4).next_to(same, DOWN, 0.6)
        with self.voiceover(
            f"{mark('need')}Hva trenger du for å bruke den? Ett helt par: en side og vinkelen rett overfor. "
            f"{mark('more')}Og så én opplysning til. Da setter du to av brøkene lik hverandre, og løser."
        ):
            self.wait_until_bookmark("need")
            self.play(FadeOut(VGroup(flipped, tip)), FadeIn(need[:2], shift=UP * 0.1))
            self.play(Indicate(tri.pair(0), color=ACCENT, scale_factor=1.06), run_time=1)
            self.wait_until_bookmark("more")
            self.play(FadeIn(need[2], shift=UP * 0.1))
        self.clear()

    # --- 2 · finne en side ---------------------------------------------------------------------

    def find_side(self):
        self.section(2)
        tri = self.example(0.62, LEFT * 3.7 + UP * 0.7, lengths=(r"a = 4", r"b = \,?", None))
        exact = VGroup(
            MathTex(r"\sin 30^\circ = \frac{1}{2}", font_size=38),
            MathTex(r"\sin 45^\circ = \frac{\sqrt{2}}{2}", font_size=38),
        ).arrange(RIGHT, buff=0.6)
        exact_card = VGroup(SurroundingRectangle(exact, color=ACCENT, buff=0.25, corner_radius=0.1,
                                                 fill_color=FILL, fill_opacity=0.3), exact)
        exact_card.move_to(LEFT * 3.7 + DOWN * 2.1)
        with self.voiceover(
            f"Tilbake til trekanten fra starten. {mark('a')}Vinkel A er tretti grader, og siden a er fire. "
            f"Det er et helt par. {mark('b')}Vinkel B er førtifem grader, og vi leter etter siden b rett overfor den."
        ):
            self.play(FadeIn(tri))
            self.wait_until_bookmark("a")
            self.play(Indicate(tri.pair(0), color=ACCENT, scale_factor=1.06), run_time=1)
            self.wait_until_bookmark("b")
            self.play(Indicate(tri.pair(1), color=FG, scale_factor=1.06), run_time=1)

        e1 = MathTex(r"\frac{b}{\sin 45^\circ}", "=", r"\frac{4}{\sin 30^\circ}", font_size=44)
        e1[2].set_color(ACCENT)
        e2 = MathTex(r"b = \frac{4 \cdot \sin 45^\circ}{\sin 30^\circ}", font_size=44)
        e3 = MathTex(r"b = \frac{4 \cdot \frac{\sqrt{2}}{2}}{\frac{1}{2}}", r"= 4\sqrt{2}", font_size=44)
        e4 = MathTex(r"b \approx 5{,}66", font_size=44)
        stack = VGroup(e1, e2, e3, e4).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(RIGHT * 3.0 + DOWN * 0.2)
        with self.voiceover(
            f"{mark('e1')}Vi setter de to parene lik hverandre, med b øverst: b delt på sinus førtifem er lik fire "
            f"delt på sinus tretti. {mark('e2')}Gang med sinus førtifem på begge sider, så står b alene. "
            f"{mark('vals')}Sinus tretti er en halv, og sinus førtifem er kvadratroten av to delt på to. Dem bør du "
            f"kunne utenat. {mark('e3')}Å dele på en halv er det samme som å gange med to, så b blir fire "
            f"kvadratroten av to. {mark('e4')}Det er omtrent fem komma seks seks."
        ):
            for key, eq in (("e1", e1), ("e2", e2)):
                self.wait_until_bookmark(key)
                self.play(Write(eq), run_time=1.4)
            self.wait_until_bookmark("vals")
            self.play(FadeIn(exact_card, shift=UP * 0.15))
            self.wait_until_bookmark("e3")
            self.play(Write(e3), run_time=1.6)
            self.wait_until_bookmark("e4")
            self.play(Write(e4))
            box = SurroundingRectangle(VGroup(e3[1]), color=ACCENT, buff=0.12, corner_radius=0.06)
            new_b = self.example(0.62, LEFT * 3.7 + UP * 0.7, lengths=(None, r"b = 4\sqrt{2}", None)).lengths[1]
            self.play(Create(box), Transform(tri.lengths[1], new_b))

        check = MathTex(r"B > A \;\Rightarrow\; b > a", r"\qquad 5{,}66 > 4", font_size=38, color=ACCENT)
        check.next_to(stack, DOWN, 0.45).align_to(stack, LEFT)
        with self.voiceover(
            f"{mark('check')}Er det rimelig? B er større enn A, og den største vinkelen står alltid overfor den "
            f"lengste siden. Så b må være lengre enn a. {mark('num')}Og det er den."
        ):
            self.wait_until_bookmark("check")
            self.play(Indicate(VGroup(tri.marks[1], tri.edges[1]), color=ACCENT), FadeIn(check[0]))
            self.wait_until_bookmark("num")
            self.play(FadeIn(check[1]))
        self.clear()

    # --- 3 · finne en vinkel ---------------------------------------------------------------------

    def find_angle(self):
        self.section(3)
        tri = self.example(0.62, LEFT * 3.7 + UP * 0.4, lengths=(r"a = 4", r"b = 4\sqrt{2}", None),
                           degrees=(r"30^\circ", r"?", None))
        e1 = rule_tex((r"\frac{\sin B}{b}", "=", r"\frac{\sin A}{a}"), font_size=44)
        e1[0].set_color(FG)
        e1[2].set_color(ACCENT)
        e2 = MathTex(r"\frac{\sin B}{4\sqrt{2}}", "=", r"\frac{\sin 30^\circ}{4}", font_size=44)
        e2[2].set_color(ACCENT)
        e3 = MathTex(r"\sin B = \frac{4\sqrt{2} \cdot \frac{1}{2}}{4} = \frac{\sqrt{2}}{2}", font_size=44)
        e4 = MathTex(r"B = \sin^{-1}\!\left(\frac{\sqrt{2}}{2}\right) = 45^\circ", font_size=44)
        stack = VGroup(e1, e2, e3, e4).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(RIGHT * 3.0 + DOWN * 0.1)
        with self.voiceover(
            "Nå snur vi på det. Du kjenner begge sidene, a er fire og b er fire kvadratroten av to, og vinkel A er "
            f"tretti grader. {mark('q')}Hvor stor er vinkel B? {mark('e1')}Vi leter etter en vinkel, så sinus "
            "står øverst: sinus B delt på b er lik sinus A delt på a."
        ):
            self.play(FadeIn(tri))
            self.wait_until_bookmark("q")
            self.play(Circumscribe(tri.degrees[1], color=ACCENT, fade_out=True), run_time=1.2)
            self.wait_until_bookmark("e1")
            self.play(Write(e1), run_time=1.4)

        with self.voiceover(
            f"{mark('e2')}Sett inn tallene. {mark('e3')}Gang med fire kvadratroten av to på begge sider, så får "
            f"du sinus B lik kvadratroten av to delt på to. {mark('e4')}Hvilken vinkel har den sinusverdien? "
            "Sinus invers på kalkulatoren svarer førtifem grader, akkurat vinkelen vi startet med."
        ):
            for key, eq in (("e2", e2), ("e3", e3), ("e4", e4)):
                self.wait_until_bookmark(key)
                self.play(Write(eq), run_time=1.5)
            new_deg = self.example(0.62, LEFT * 3.7 + UP * 0.4).degrees[1]
            self.play(Transform(tri.degrees[1], new_deg), Create(SurroundingRectangle(e4, color=ACCENT, buff=0.12)))

        with self.voiceover(
            "Men det er ikke hele svaret. Det finnes en vinkel til med nøyaktig samme sinus. Den kommer snart."
        ):
            self.play(Indicate(e4, color=ACCENT), run_time=1.2)
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        tri = self.example(0.56, LEFT * 4.3 + UP * 0.6, lengths=(r"a = 4", "b", None), font_size=30)
        wrong = VGroup(
            MathTex(r"\frac{b}{\sin 30^\circ} = \frac{4}{\sin 45^\circ}", font_size=42, color=RED),
            MathTex(r"b = 2\sqrt{2} \approx 2{,}83", font_size=42, color=RED),
        ).arrange(RIGHT, buff=0.6)
        why = Text("b står overfor den største vinkelen, men 2,83 < 4", font_size=26, color=MUTED)
        right = VGroup(
            MathTex(r"\frac{b}{\sin 45^\circ} = \frac{4}{\sin 30^\circ}", font_size=42, color=GREEN),
            MathTex(r"b = 4\sqrt{2} \approx 5{,}66", font_size=42, color=GREEN),
        ).arrange(RIGHT, buff=0.6)
        tip = Text("Siden og vinkelen i samme brøk står rett overfor hverandre", font_size=26, color=MUTED)
        rows = VGroup(wrong, why, right, tip).arrange(DOWN, buff=0.5)
        for row in rows:
            fit(row, 7.4)
        rows.move_to(RIGHT * 2.7 + DOWN * 0.2)
        with self.voiceover(
            "Den vanligste feilen er å sette en side sammen med feil vinkel. "
            f"{mark('wrong')}Her står b over sinus tretti, og fire over sinus førtifem. Da får du b lik to "
            f"kvadratroten av to, omtrent to komma åtte tre. {mark('why')}Men b står overfor den største vinkelen, "
            "så b skal være lengre enn a. To komma åtte tre er kortere enn fire. Noe er galt."
        ):
            self.play(FadeIn(tri))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong), run_time=1.8)
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("why")
            self.play(FadeIn(why), Indicate(tri.pair(1), color=ACCENT, scale_factor=1.06), run_time=1.2)

        with self.voiceover(
            f"{mark('right')}Siden og vinkelen i samme brøk må stå rett overfor hverandre: b sammen med B, "
            f"{mark('aA')}og a sammen med A. Da får du fire kvadratroten av to, som før. "
            f"{mark('tip')}Så finn parene i figuren først."
        ):
            self.wait_until_bookmark("right")
            self.play(Write(right), Indicate(tri.pair(1), color=ACCENT, scale_factor=1.06), run_time=1.6)
            self.wait_until_bookmark("aA")
            self.play(Indicate(tri.pair(0), color=ACCENT, scale_factor=1.06), run_time=1)
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

        self.two_angles()

    def two_angles(self):
        """The second mistake: stopping at the calculator's angle, when 180° − v also fits."""
        self.heading(4)
        k = 0.8
        A, B, C = placed(EXAMPLE, k, LEFT * 3.65 + DOWN * 0.3)
        near = A + NEAR_B * k
        far_tri = VGroup(
            Line(A, B, color=FG, stroke_width=4),
            Line(A, C, color=FG, stroke_width=4),
            Line(C, B, color=FG, stroke_width=4),
            corner(B, C, A, FG, 0.4),
        )
        near_tri = VGroup(
            Polygon(A, near, C, stroke_width=0, fill_color=FILL, fill_opacity=0.6),
            Line(C, near, color=ACCENT, stroke_width=5),
            corner(near, C, A, ACCENT, 0.32),
        )
        arc = DashedVMobject(Arc(radius=4 * k, start_angle=-PI * 0.84, angle=PI * 0.68, arc_center=C,
                                 color=MUTED, stroke_width=2.5), num_dashes=40)
        labels = VGroup(
            MathTex("A", font_size=32).next_to(A, DL, 0.1),
            MathTex("C", font_size=32).next_to(C, UP, 0.12),
            MathTex("B", font_size=32).next_to(B, DR, 0.1),
            MathTex("B", font_size=32, color=ACCENT).next_to(near, DOWN, 0.15),
            MathTex(r"30^\circ", font_size=26).move_to(A + 0.75 * np.array([np.cos(PI / 12), np.sin(PI / 12), 0])),
            MathTex(r"45^\circ", font_size=26).move_to(B + 0.72 * np.array([np.cos(PI * 0.875), np.sin(PI * 0.875), 0])),
            MathTex(r"135^\circ", font_size=24, color=ACCENT).move_to(near + k * np.array([0.05, 0.75, 0])),
            MathTex(r"4\sqrt{2}", font_size=30).next_to((A + C) / 2, UL, 0.05),
            MathTex("4", font_size=30).next_to((C + B) / 2, UR, 0.05),
            MathTex("4", font_size=30, color=ACCENT).next_to((C + near) / 2, DR, 0.02),
        )
        base = VGroup(far_tri[:3], corner(A, B, C, FG, 0.45), labels[0], labels[1], labels[4], labels[7])

        wrong = MathTex(r"\sin B = \frac{\sqrt{2}}{2} \;\Rightarrow\; B = 45^\circ", font_size=42, color=RED)
        rule = MathTex(r"\sin v = \sin(180^\circ - v)", font_size=42)
        rule_card = VGroup(SurroundingRectangle(rule, color=ACCENT, buff=0.22, corner_radius=0.1,
                                                fill_color=FILL, fill_opacity=0.3), rule)
        check = MathTex(r"30^\circ + 135^\circ = 165^\circ < 180^\circ", font_size=40)
        right = MathTex(r"B = 45^\circ", r"\quad \text{eller} \quad", r"B = 135^\circ", font_size=44, color=GREEN)
        rows = VGroup(wrong, rule_card, check, right).arrange(DOWN, buff=0.55)
        for row in rows:
            fit(row, 6.0)
        rows.move_to(RIGHT * 3.6 + DOWN * 0.2)
        with self.voiceover(
            f"Den andre feilen skjer når du finner en vinkel. {mark('wrong')}Sinus B ble kvadratroten av to delt "
            "på to, og kalkulatoren sa førtifem grader. Men sinus til hundre og trettifem grader er også "
            f"kvadratroten av to delt på to. {mark('rule')}Det gjelder alltid: sinus til v er lik sinus til "
            "hundre og åtti minus v."
        ):
            self.play(Create(base[0]), FadeIn(base[1:]), run_time=1.5)
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong), Create(far_tri[3]), FadeIn(labels[2], labels[5], labels[8]), run_time=1.5)
            self.wait_until_bookmark("rule")
            self.play(FadeIn(rule_card, shift=UP * 0.15))

        with self.voiceover(
            f"{mark('fig')}Se på figuren. B ligger fire unna C, {mark('circle')}altså et sted på denne sirkelen. "
            f"Den treffer grunnlinjen to steder, {mark('two')}og begge gir en trekant med de samme målene. "
            f"{mark('check')}Sjekk vinkelsummen: tretti pluss hundre og trettifem er hundre og sekstifem, under "
            "hundre og åtti. Da finnes begge trekantene. Hadde summen blitt over hundre og åtti, ville bare den spisse "
            f"vinkelen passet. {mark('right')}Her er svaret: B er førtifem eller hundre og trettifem grader."
        ):
            self.wait_until_bookmark("fig")
            self.play(Indicate(VGroup(labels[1], far_tri[2], labels[8]), color=ACCENT), run_time=1.2)
            self.wait_until_bookmark("circle")
            self.play(Create(arc), run_time=1.5)
            self.play(Flash(B, color=ACCENT, line_length=0.2), Flash(near, color=ACCENT, line_length=0.2))
            self.wait_until_bookmark("two")
            self.play(FadeIn(near_tri[0]), Create(near_tri[1]), FadeIn(labels[3], labels[9]), run_time=1.2)
            self.play(FadeIn(near_tri[2]), FadeIn(labels[6]))
            self.wait_until_bookmark("check")
            self.play(Write(check))
            self.wait_until_bookmark("right")
            self.play(Write(right), Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen 1T vår 2025 · Del 2 · Oppgave 3", font_size=26, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=20, color=MUTED),
        ).arrange(DOWN, buff=0.12, aligned_edge=RIGHT).to_corner(UR, buff=0.5)
        fig = dodecagon(1.45, UP * 1.05)
        task = VGroup(
            Text("En tolvkant er innskrevet i en sirkel. Se figuren ovenfor. Tolvkanten er satt sammen", font_size=24),
            Text("av tolv like store likebeinte trekanter. Arealet av tolvkanten er 120.", font_size=24),
            Text("a)  Bestem diameter i sirkelen. Gi svaret eksakt.", font_size=24),
            Text("b)  Bestem omkretsen av tolvkanten. Gi svaret eksakt.", font_size=24),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        task[2].shift(DOWN * 0.15)
        task[3].shift(DOWN * 0.15)
        frame = SurroundingRectangle(task, color=LINE, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(fig, DOWN, 0.4)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra 1T våren 2025, del 2. "
            f"{mark('task')}En tolvkant er innskrevet i en sirkel, satt sammen av tolv like store likebeinte "
            f"trekanter. Arealet er hundre og tjue. {mark('ab')}Du skal finne diameteren i sirkelen og omkretsen "
            "av tolvkanten, begge eksakt. Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source), FadeIn(fig))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task[:2]), run_time=2.5)
            self.wait_until_bookmark("ab")
            self.play(FadeIn(task[2:], shift=UP * 0.1))
        self.wait(1)
        self.clear()

        self.part_a()
        self.part_b()

    def part_a(self):
        h = self.heading(5)
        fig = dodecagon(2.3, LEFT * 3.7 + DOWN * 0.45)
        c, v0, v1 = fig.center_point, fig.corners[0], fig.corners[1]
        piece = Polygon(c, v0, v1, color=ACCENT, stroke_width=4, fill_color=ACCENT, fill_opacity=0.35)
        r_labels = VGroup(
            MathTex("r", font_size=34, color=ACCENT).next_to((c + v0) / 2, DOWN, 0.12),
            MathTex("r", font_size=34, color=ACCENT).next_to((c + v1) / 2, UL, 0.05),
        )
        part = Text("a)", font_size=30, color=MUTED)
        e1 = MathTex(r"12 \cdot \frac{1}{2} \cdot r^2 \cdot \sin 30^\circ = 120", font_size=44)
        e2 = MathTex(r"3r^2 = 120", font_size=44)
        e3 = MathTex(r"r^2 = 40 \quad\Rightarrow\quad r = \sqrt{40} = 2\sqrt{10}", font_size=44)
        e4 = MathTex(r"d = 2r = 4\sqrt{10}", font_size=48)
        stack = VGroup(part, e1, e2, e3, e4).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
        fit(stack, 6.6).move_to(RIGHT * 3.2 + DOWN * 0.2)
        with self.voiceover(
            f"Først a. {mark('tri')}Hver av de tolv trekantene har to sider som er radier, med tretti grader "
            f"mellom. {mark('e1')}Arealsetningen gir arealet av én trekant, og tolv av dem er hundre og tjue. "
            f"{mark('e2')}Sinus tretti er en halv, så venstresiden blir tre r i andre. {mark('e3')}Da er r i andre "
            f"førti, og r er kvadratroten av førti, altså to kvadratroten av ti. {mark('e4')}Diameteren er to r: "
            "fire kvadratroten av ti."
        ):
            self.play(FadeIn(fig), FadeIn(part))
            self.wait_until_bookmark("tri")
            self.play(FadeIn(piece), FadeIn(r_labels), Indicate(fig.deg, color=ACCENT))
            for key, eq in (("e1", e1), ("e2", e2), ("e3", e3)):
                self.wait_until_bookmark(key)
                self.play(Write(eq), run_time=1.5)
            self.wait_until_bookmark("e4")
            self.play(Write(e4), Create(SurroundingRectangle(e4, color=ACCENT, buff=0.15, corner_radius=0.06)))
        # Keep the heading and the highlighted piece: part b zooms in on it.
        self.play(*(FadeOut(m) for m in self.mobjects if m not in (h, piece)), run_time=0.6)
        self.piece = piece

    def part_b(self):
        # The highlighted piece grows into one big isosceles triangle: apex at the bottom, base s on top.
        o = LEFT * 3.7 + DOWN * 2.6
        leg = 4.6
        right_base = o + leg * np.array([np.cos(PI * 75 / 180), np.sin(PI * 75 / 180), 0])
        left_base = o + leg * np.array([np.cos(PI * 105 / 180), np.sin(PI * 105 / 180), 0])
        tri = Tri([o, right_base, left_base], letters=(None,) * 3,
                  lengths=("s", r"r = 2\sqrt{10}", "r"), degrees=(r"30^\circ", r"75^\circ", r"75^\circ"),
                  colors=(ACCENT, FG, FG), radius=0.7, font_size=34)
        tri.degrees[0].move_to(o + UP * 1.3)  # the 30° apex is too narrow right at its arc
        outline = Polygon(o, right_base, left_base, color=ACCENT, stroke_width=4, fill_color=ACCENT, fill_opacity=0.15)
        part = Text("b)", font_size=30, color=MUTED)
        e0 = MathTex(r"\frac{180^\circ - 30^\circ}{2} = 75^\circ", font_size=42)
        e1 = MathTex(r"\frac{s}{\sin 30^\circ}", "=", r"\frac{r}{\sin 75^\circ}", font_size=46)
        e1[0].set_color(ACCENT)
        e2 = MathTex(r"s = \frac{2\sqrt{10} \cdot \sin 30^\circ}{\sin 75^\circ}", r"= \frac{\sqrt{10}}{\sin 75^\circ}",
                     font_size=44)
        stack = VGroup(part, e0, e1, e2).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        fit(stack, 6.6).move_to(RIGHT * 3.0 + DOWN * 0.1)
        with self.voiceover(
            "Så b, og her kommer sinussetningen inn. Omkretsen er tolv sidekanter, så vi trenger sidekanten s. "
            f"{mark('zoom')}Vi ser nærmere på én trekant. {mark('base')}Den er likebeint, så vinklene ved "
            "grunnlinjen er like store. Hundreåtti minus tretti er hundre og femti, og halvparten er syttifem grader."
        ):
            self.play(FadeIn(part))
            self.wait_until_bookmark("zoom")
            self.play(ReplacementTransform(self.piece, outline), run_time=1.5)
            self.play(FadeIn(VGroup(*tri.edges, tri.marks[0], tri.degrees[0], tri.lengths[0])), FadeOut(outline))
            self.wait_until_bookmark("base")
            self.play(FadeIn(VGroup(tri.marks[1], tri.marks[2], tri.degrees[1], tri.degrees[2])), Write(e0))

        with self.voiceover(
            f"{mark('p1')}Nå har vi to par. Sidekanten s står overfor toppvinkelen på tretti grader, "
            f"{mark('p2')}og hver radius står overfor en vinkel på syttifem grader. {mark('e1')}Sinussetningen gir: "
            f"s delt på sinus tretti er lik r delt på sinus syttifem. {mark('e2')}Gang med sinus tretti og sett inn "
            "r. Da er s lik kvadratroten av ti delt på sinus syttifem."
        ):
            self.wait_until_bookmark("p1")
            self.play(Indicate(tri.pair(0), color=ACCENT, scale_factor=1.06), run_time=1.2)
            self.wait_until_bookmark("p2")
            self.play(FadeIn(tri.lengths[1], tri.lengths[2]))
            self.play(Indicate(tri.pair(1), color=ACCENT, scale_factor=1.06), run_time=1.2)
            self.wait_until_bookmark("e1")
            self.play(Write(e1), run_time=1.5)
            self.wait_until_bookmark("e2")
            self.play(Write(e2), run_time=2)

        # CAS gives sin 75° exactly and simplifies; del 2 allows digital tools.
        top = MathTex(r"s = \frac{\sqrt{10}}{\sin 75^\circ}", font_size=44)
        rows = VGroup(
            MathTex(r"1", r"\quad \sin(75^\circ)", r"\;\to\;", r"\frac{\sqrt{6} + \sqrt{2}}{4}", font_size=40),
            MathTex(r"2", r"\quad \frac{\sqrt{10}}{\sin(75^\circ)}", r"\;\to\;", r"2\sqrt{15} - 2\sqrt{5}", font_size=40),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        for row in rows:
            row[0].set_color(MUTED)
            row[3].set_color(ACCENT)
        cas_box = SurroundingRectangle(rows, color=AXIS, buff=0.3, corner_radius=0.08, fill_color=LINE,
                                       fill_opacity=0.35, stroke_width=2)
        cas_tag = Text("CAS", font_size=22, color=MUTED).next_to(cas_box, UP, 0.1, LEFT)
        cas = VGroup(cas_box, rows, cas_tag)
        s_line = MathTex(r"s = 2\sqrt{15} - 2\sqrt{5}", font_size=44)
        o_line = MathTex(r"O = 12s = 24\left(\sqrt{15} - \sqrt{5}\right)", r"\approx 39{,}3", font_size=44)
        stack2 = VGroup(top, cas, s_line, o_line).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        if stack2.height > 6.2:  # keep the boxed answer clear of the bottom edge
            stack2.scale(6.2 / stack2.height)
        fit(stack2, 6.6).move_to(RIGHT * 3.0 + DOWN * 0.1)
        with self.voiceover(
            "Sinus syttifem kan du ikke utenat. Men på del 2 kan du bruke digitale verktøy, så du ber CAS om den "
            f"eksakte verdien. {mark('cas1')}Den er kvadratroten av seks pluss kvadratroten av to, delt på fire. "
            f"{mark('cas2')}CAS kan også regne ut hele brøken. {mark('s')}Da får du s lik to kvadratroten av "
            "femten, minus to kvadratroten av fem."
        ):
            self.play(FadeOut(VGroup(part, e0, e1, e2[0])), ReplacementTransform(e2[1], top[0][1:]),
                      FadeIn(top[0][0]), run_time=1)
            self.play(FadeIn(cas_box), FadeIn(cas_tag))
            self.wait_until_bookmark("cas1")
            self.play(FadeIn(rows[0], shift=RIGHT * 0.1))
            self.wait_until_bookmark("cas2")
            self.play(FadeIn(rows[1], shift=RIGHT * 0.1))
            self.wait_until_bookmark("s")
            self.play(Write(s_line))
            new_s = MathTex(r"s = 2\sqrt{15} - 2\sqrt{5}", font_size=30, color=ACCENT)
            new_s.move_to(tri.lengths[0]).align_to(tri.lengths[0], DOWN)
            self.play(Transform(tri.lengths[0], new_s))

        with self.voiceover(
            f"{mark('o')}Omkretsen er tolv sidekanter: tjuefire ganger, parentes, kvadratroten av femten minus "
            f"kvadratroten av fem. {mark('approx')}Det er omtrent trettini komma tre."
        ):
            self.wait_until_bookmark("o")
            self.play(Write(o_line[0]), run_time=1.6)
            self.wait_until_bookmark("approx")
            self.play(FadeIn(o_line[1]), Create(SurroundingRectangle(o_line, color=ACCENT, buff=0.15, corner_radius=0.06)))
        self.clear()

        self.heading(5)
        fig = dodecagon(2.3, LEFT * 3.7 + DOWN * 0.45)
        lines = VGroup(
            VGroup(Text("Tolvkanten", font_size=26, color=MUTED),
                   MathTex(r"O = 24\left(\sqrt{15} - \sqrt{5}\right) \approx 39{,}3", font_size=42)),
            VGroup(Text("Sirkelen", font_size=26, color=MUTED),
                   MathTex(r"\pi d = 4\pi\sqrt{10} \approx 39{,}7", font_size=42)),
            VGroup(Text("Med cosinussetningen", font_size=26, color=MUTED),
                   MathTex(r"O = 24\sqrt{20 - 10\sqrt{3}}", font_size=42),
                   Text("samme tall, annen form", font_size=24, color=MUTED)),
        )
        for g in lines:
            g.arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        lines.arrange(DOWN, aligned_edge=LEFT, buff=0.55)
        fit(lines, 6.6).move_to(RIGHT * 3.2 + DOWN * 0.2)
        with self.voiceover(
            f"Er det rimelig? {mark('poly')}Tolvkanten ligger like innenfor sirkelen, {mark('circ')}og sirkelen har "
            "omkretsen pi ganger diameteren, omtrent trettini komma sju. Tolvkanten skal ha litt mindre, og det har "
            f"den. {mark('cos')}Med cosinussetningen får du svaret på en annen form, men det er det samme tallet."
        ):
            self.play(FadeIn(fig))
            self.wait_until_bookmark("poly")
            self.play(FadeIn(lines[0]), Indicate(fig[0], color=ACCENT, scale_factor=1.02))
            self.wait_until_bookmark("circ")
            self.play(FadeIn(lines[1]), fig[2].animate.set_stroke(ACCENT, width=5))
            self.wait_until_bookmark("cos")
            self.play(FadeIn(lines[2]))
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        f = rule_tex(font_size=64).shift(UP * 1.5)
        box = SurroundingRectangle(f, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Finn ett helt par: en side og vinkelen rett overfor", font_size=28),
            Text("2. Sett det du leter etter øverst", font_size=28),
            Text("3. Leter du etter en vinkel: sjekk også 180° − v", font_size=28),
            Text("4. Kontroll: største vinkel står overfor lengste side", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.55)
        fit(recap, config.frame_width - 1.5)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        fit(more, config.frame_width - 1.0)
        with self.voiceover(
            f"Kort oppsummert: {mark('r1')}Finn ett helt par, en side og vinkelen rett overfor. {mark('r2')}Sett "
            f"det du leter etter øverst. {mark('r3')}Leter du etter en vinkel, sjekk også hundre og åtti minus v. "
            f"{mark('r4')}Og kontroller at den største vinkelen står overfor den lengste siden. {mark('more')}Vil "
            "du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel Lærings pensumhjelp. Lenken "
            "ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(f))
            for i, row in enumerate(recap, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=RIGHT * 0.2), run_time=0.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)

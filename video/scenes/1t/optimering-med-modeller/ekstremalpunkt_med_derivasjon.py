"""Ekstremalpunkt med derivasjon · Matematikk 1T · Modellering · Optimering med modeller.

Content: server/knowledge_base/1t/modellering/optimering-med-modeller.md, rule «Ekstremalpunkt med derivasjon»,
and the key points on gyldighetsområdet and answering with the value the task asks for.
Exam task: Eksamen 1T vår 2025 (MAT1021, LK20), del 2, oppgave 5b og 5c, Utdanningsdirektoratet, PDF page 20 (bokmål).
(The topic file rewrites it with V = 750 cm³; the video uses the original 450 cm³.) The solutions are our own.
Every number was checked with sympy: f(x) = x³ − 6x² + 9x + 1 gives f'(x) = 3x² − 12x + 9 = 3(x − 1)(x − 3),
f(1) = 5, f(3) = 1; (x³)' = 3x² is 3 at x = ±1 and 0 at x = 0; the box V(x) = x(12 − 2x)² = x(144 − 48x + 4x²)
= 4x³ − 48x² + 144x, V'(x) = 12x² − 96x + 144 = 12(x² − 8x + 12) = 12(x − 2)(x − 6), zeros 2 and 6,
V'(1) = 60 > 0, V'(3) = −36 < 0, V'(7) = 60 > 0, V(2) = 2 · 8² = 128, V(1) = 100, V(4) = 64, V(0) = V(6) = 0;
exam: h = 450/(πr²), O(r) = πr² + 2πr · 450/(πr²) = πr² + 900/r, O'(r) = 2πr − 900/r², O'(r) = 0 gives
2πr³ = 900, r³ = 450/π, r = ∛(450/π) ≈ 5,232 (the only solution), O'(4) = 8π − 56,25 ≈ −31,1 < 0,
O'(6) = 12π − 25 ≈ 12,7 > 0, O(5,23) ≈ 258,0 (exact minimum 3πr² ≈ 258,0), h = r at the minimum and
h(5,23) ≈ 5,24 ≈ 5,2; the task's own table row r = 2 gives h ≈ 35,8 and O ≈ 462,6.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/1t/optimering-med-modeller/ekstremalpunkt_med_derivasjon.py EkstremalpunktMedDerivasjon
Both passes:           ./render.sh scenes/1t/optimering-med-modeller/ekstremalpunkt_med_derivasjon.py EkstremalpunktMedDerivasjon [preview|final]
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

TITLE = "Hvordan finner du største og minste verdi med derivasjon? | 1T matematikk"
RULE = r"f'(x) = 0 \ \text{ og fortegnsskifte}"
TOPIC_URL = "enkellaering.no/pensum/1t/modellering/optimering-med-modeller"
AGENDA = [
    "Hva sier regelen?",
    "Eksempel: eske uten lokk",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]
# Layout: a graph on the left with its fortegnslinje under it, the algebra in a column on the right.
GRAPH_CENTER = LEFT * 2.7 + UP * 0.6
ROW_Y = -2.1  # the fortegnslinje, under the x-axis numbers
WORD_Y = -2.7  # «vokser» / «avtar» under it
RIGHT_X = 3.75  # centre of the right-hand column
R0 = (450 / PI) ** (1 / 3)  # the exam's radius with the smallest surface, ≈ 5,23


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def rule_f(x: float) -> float:
    return x**3 - 6 * x**2 + 9 * x + 1


def rule_df(x: float) -> float:
    return 3 * x**2 - 12 * x + 9


def volume(x: float) -> float:
    return x * (12 - 2 * x) ** 2


def surface(r: float) -> float:
    return PI * r**2 + 900 / r


def graph_axes(x_range, y_range, x_numbers, y_numbers) -> Axes:
    return Axes(
        x_range=x_range, y_range=y_range, x_length=5.6, y_length=3.7,
        axis_config={"color": AXIS, "include_numbers": True, "font_size": 20},
        x_axis_config={"numbers_to_include": x_numbers},
        y_axis_config={"numbers_to_include": y_numbers},
    ).move_to(GRAPH_CENTER)


def axis_names(axes: Axes, x_name: str, y_name: str) -> VGroup:
    return VGroup(
        MathTex(x_name, font_size=28, color=MUTED).next_to(axes.x_axis.get_end(), UP, 0.15),
        MathTex(y_name, font_size=28, color=MUTED).next_to(axes.y_axis.get_end(), RIGHT, 0.15),
    )


def tangent(axes: Axes, x0: float, y0: float, slope: float, half: float = 0.9) -> Line:
    """The tangent through (x0, y0), drawn with the same length on screen however steep it is."""
    p = axes.c2p(x0, y0)
    d = axes.c2p(x0 + 1, y0 + slope) - p
    d = d / np.linalg.norm(d) * half
    return Line(p - d, p + d, color=ACCENT, stroke_width=5)


def sign_row(axes: Axes, name: str, cuts, signs, zeros, y: float = ROW_Y, gap: float = 0.2) -> VGroup:
    """A fortegnslinje on the graph's x-scale: solid where positive, dashed where negative, 0 at each zero.
    `cuts` are the ends and the zeros, left to right. Parts: [0] the name, [1] one segment per interval, [2] the 0s."""
    xs = [axes.c2p(c, 0)[0] for c in cuts]
    parts = VGroup()
    for a, b, ca, cb, positive in zip(xs, xs[1:], cuts, cuts[1:], signs):
        start = np.array([a + (gap if ca in zeros else 0), y, 0])
        end = np.array([b - (gap if cb in zeros else 0), y, 0])
        if positive:
            parts.add(Line(start, end, color=FG, stroke_width=4))
        else:
            parts.add(DashedLine(start, end, color=FG, stroke_width=4, dash_length=0.1, dashed_ratio=0.55))
    marks = VGroup(*(MathTex("0", font_size=30).move_to([axes.c2p(z, 0)[0], y, 0]) for z in zeros))
    label = MathTex(name, font_size=32).next_to([xs[0], y, 0], LEFT, 0.3)
    return VGroup(label, parts, marks)


def interval_words(axes: Axes, cuts, words, y: float = WORD_Y) -> VGroup:
    xs = [axes.c2p(c, 0)[0] for c in cuts]
    return VGroup(*(
        Text(w, font_size=24, color=ACCENT if w == "vokser" else MUTED).move_to([(a + b) / 2, y, 0])
        for a, b, w in zip(xs, xs[1:], words)
    ))


def guide(axes: Axes, x: float, y: float) -> DashedLine:
    """A faint line from a turning point down to the x-axis."""
    return DashedLine(axes.c2p(x, y), axes.c2p(x, 0), color=AXIS, stroke_width=2, dash_length=0.08)


def sheet(cut: float, k: float) -> VGroup:
    """The 12 cm square sheet with a square of side `cut` cm gone from each corner, k screen units per cm.
    Parts: [0] the cross-shaped sheet, [1] the cut-away corners (dashed), [2] the fold lines (dashed)."""
    a, c = 6 * k, (6 - cut) * k
    pts = [(-c, a), (c, a), (c, c), (a, c), (a, -c), (c, -c), (c, -a), (-c, -a), (-c, -c), (-a, -c), (-a, c), (-c, c)]
    body = Polygon(*(np.array([px, py, 0]) for px, py in pts), color=FG, stroke_width=3,
                   fill_color=FILL, fill_opacity=0.7)
    m = (a + c) / 2
    corners = VGroup(*(
        DashedVMobject(Square(cut * k, color=AXIS, stroke_width=2).move_to([sx * m, sy * m, 0]), num_dashes=12)
        for sx in (-1, 1) for sy in (-1, 1)
    ))
    folds = DashedVMobject(Square(2 * c, color=AXIS, stroke_width=2), num_dashes=24)
    return VGroup(body, corners, folds)


def open_box(cut: float, k: float) -> VGroup:
    """The folded box in an oblique view: bottom side (12 − 2·cut) cm, height `cut` cm.
    Parts: [0] the inside walls, [1] the front, [2] the right side."""
    s, h = (12 - 2 * cut) * k, cut * k
    d = np.array([0.42, 0.26, 0]) * s  # depth, drawn up and to the right
    fbl, fbr = ORIGIN, RIGHT * s
    ftl, ftr = fbl + UP * h, fbr + UP * h
    inner = {"color": FG, "stroke_width": 2, "fill_color": FILL, "fill_opacity": 0.3}
    outer = {"color": FG, "stroke_width": 3, "fill_color": FILL, "fill_opacity": 1}
    inside = VGroup(
        Polygon(fbl, fbr, fbr + d, fbl + d, **inner),  # floor
        Polygon(fbl + d, fbr + d, ftr + d, ftl + d, **inner),  # back wall
        Polygon(fbl, fbl + d, ftl + d, ftl, **inner),  # left wall
    )
    return VGroup(inside, Polygon(fbl, fbr, ftr, ftl, **outer), Polygon(fbr, fbr + d, ftr + d, ftr, **outer))


def cylinder(w: float = 1.5, h: float = 1.9) -> VGroup:
    """A tin without a lid: the exam's sketch."""
    e = w * 0.3
    bottom = Ellipse(width=w, height=e, color=FG, stroke_width=3, fill_color=FILL, fill_opacity=1).shift(DOWN * h / 2)
    body = Rectangle(width=w, height=h, stroke_width=0, fill_color=FILL, fill_opacity=1)
    sides = VGroup(Line(LEFT * w / 2 + DOWN * h / 2, LEFT * w / 2 + UP * h / 2),
                   Line(RIGHT * w / 2 + DOWN * h / 2, RIGHT * w / 2 + UP * h / 2)).set_stroke(FG, 3)
    top = Ellipse(width=w, height=e, color=FG, stroke_width=3, fill_color=LINE, fill_opacity=1).shift(UP * h / 2)
    return VGroup(bottom, body, sides, top)


def step(text: str, *body: Mobject, buff: float = 0.15) -> VGroup:
    """A step in the right-hand column: a small grey caption over its maths."""
    return VGroup(Text(text, font_size=24, color=MUTED), *body).arrange(DOWN, aligned_edge=LEFT, buff=buff)


def column(*items: Mobject, buff: float = 0.4, y: float = 0.1) -> VGroup:
    col = VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)
    fit(col, 6.0)
    return col.move_to([RIGHT_X, y, 0])


class EkstremalpunktMedDerivasjon(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.the_rule()
        self.example()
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

    def rule_card(self, font_size: int = 44) -> VGroup:
        rule = MathTex(RULE, font_size=font_size)
        card = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.12, fill_color=FILL, fill_opacity=0.35)
        return VGroup(card, rule)

    def stack(self, first: Mobject, *rest: Mobject, buff=0.25) -> VGroup:
        """Lines under first with their leading "=" under first's "=" (the last glyph of first[0])."""
        anchor = first[0][-1]
        prev = first
        for line in rest:
            line.next_to(prev, DOWN, buff)
            line.shift(RIGHT * (anchor.get_x() - line[0][0].get_x()))
            prev = line
        return VGroup(first, *rest)

    def box_axes(self, x_max: float = 6.5) -> tuple[Axes, VGroup]:
        """Axes for V(x) = x(12 − 2x)²: top (2, 128), zero at x = 6."""
        axes = graph_axes([0, x_max, 1], [0, 150, 25], list(range(1, int(x_max) + 1)), [50, 100])
        return axes, axis_names(axes, "x", r"V\ (\text{cm}^3)")

    # --- intro: a box folded from a sheet, then the agenda ---------------------------------------

    def intro(self):
        cut = ValueTracker(1.0)
        k_net, k_box = 0.25, 0.26
        net_center = LEFT * 4.6 + UP * 1.45
        box_anchor = LEFT * 4.6 + DOWN * 3.2  # bottom centre of the box
        net = always_redraw(lambda: sheet(cut.get_value(), k_net).move_to(net_center))
        box = always_redraw(lambda: open_box(cut.get_value(), k_box).move_to(box_anchor, aligned_edge=DOWN))
        side = MathTex(r"12\ \text{cm}", font_size=28, color=MUTED).next_to(net_center + UP * 6 * k_net, UP, 0.1)
        x_tag = MathTex("x", font_size=30, color=ACCENT)
        x_tag.add_updater(lambda m: m.next_to(
            net_center + np.array([-6 * k_net + cut.get_value() * k_net / 2, 6 * k_net, 0]), UP, 0.1),
            call_updater=True)  # placed before the first frame
        fold = VGroup(Arrow(net_center + DOWN * 1.65, net_center + DOWN * 2.75, buff=0, color=AXIS, stroke_width=4),
                      Text("brett opp", font_size=24, color=MUTED))
        fold[1].next_to(fold[0], RIGHT, 0.15)

        def readout(x: str, v: str, color=FG) -> VGroup:
            return VGroup(MathTex(rf"x = {x}\ \text{{cm}}", font_size=36),
                          MathTex(rf"V = {v}", font_size=36, color=color)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)

        values = [readout("1", r"100\ \text{cm}^3"), readout("4", r"64\ \text{cm}^3"),
                  readout("?", r"\text{størst?}", ACCENT)]
        for v in values:
            v.move_to(LEFT * 1.3 + DOWN * 1.9, aligned_edge=LEFT).shift(LEFT * 0.6)

        title = fit(Text("Ekstremalpunkt\nmed derivasjon", font_size=60, weight=BOLD, line_spacing=1.0), 5.6)
        sub = fit(Text("Matematikk 1T · Optimering med modeller", font_size=26, color=MUTED), 5.6)
        card = self.rule_card(42)
        right = VGroup(title, sub, card).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.9 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(net, side, x_tag, fold, box, right, brand)

        shown = values[0].copy()
        with self.voiceover(
            "Du har et kvadratisk ark, tolv ganger tolv centimeter. "
            f"{mark('cut')}Du klipper bort et kvadrat i hvert hjørne, {mark('fold')}og bretter opp kantene til en "
            f"eske uten lokk. {mark('x1')}Klipper du én centimeter, rommer esken hundre kubikkcentimeter. "
            f"{mark('x4')}Klipper du fire, bare sekstifire. {mark('q')}Hvor mye skal du klippe for at esken skal "
            f"romme mest mulig? {mark('rule')}Det finner du med derivasjon."
        ):
            self.wait_until_bookmark("cut")
            self.play(Indicate(x_tag, color=ACCENT, scale_factor=1.6), run_time=1)
            self.wait_until_bookmark("fold")
            self.play(Indicate(fold, color=ACCENT, scale_factor=1.1), run_time=1)
            self.wait_until_bookmark("x1")
            self.play(FadeIn(shown, shift=LEFT * 0.2))
            self.wait_until_bookmark("x4")
            self.play(cut.animate.set_value(4), FadeOut(shown), run_time=2)
            shown = values[1].copy()
            self.play(FadeIn(shown, shift=LEFT * 0.2), run_time=0.5)
            self.wait_until_bookmark("q")
            self.play(FadeOut(shown), run_time=0.3)
            shown = values[2].copy()
            self.play(cut.animate.set_value(1.5), FadeIn(shown), run_time=1.5)
            self.play(cut.animate.set_value(2.5), run_time=1.2)
            self.wait_until_bookmark("rule")
            self.play(Circumscribe(card, color=ACCENT, fade_out=True), run_time=1.5)
        net.clear_updaters()
        box.clear_updaters()
        x_tag.clear_updaters()

        # The agenda: times come from the previous render (see enkel/chapters.py).
        names = VGroup(*(Text(t, font_size=30) for t in AGENDA)).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        times = VGroup()
        for name, t in zip(names, AGENDA):
            when = self.chapters.shown(t)
            time = Text(when or "–:––", font_size=30, color=ACCENT if when else LINE).next_to(name, LEFT, 0.45)
            times.add(time.align_to(name[0], DOWN))  # on the baseline: each title starts with a capital
        head = Text("I denne videoen", font_size=28, color=MUTED)
        agenda = fit(VGroup(head, VGroup(times, names)).arrange(DOWN, aligned_edge=LEFT, buff=0.5), 6.3)
        agenda.move_to(RIGHT * 3.5)
        rows = [VGroup(tm, nm) for tm, nm in zip(times, names)]
        with self.voiceover(
            f"I denne videoen ser vi først {mark('r1')}hva regelen sier, og hvorfor den deriverte er null i et "
            f"toppunkt. {mark('r2')}Så regner vi ut den beste esken steg for steg. {mark('r3')}Vi tar de vanligste "
            f"feilene, {mark('r4')}løser en ekte eksamensoppgave, {mark('r5')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(net, side, x_tag, fold, box, shown, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, r in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(r, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva sier regelen ----------------------------------------------------------------

    def the_rule(self):
        self.section(1)
        axes = graph_axes([0, 4.5, 1], [0, 7, 1], [1, 2, 3, 4], [2, 4, 6])
        graph = axes.plot(rule_f, x_range=[0, 4.15], color=FG, stroke_width=5)
        t = ValueTracker(0.25)
        line = always_redraw(lambda: tangent(axes, t.get_value(), rule_f(t.get_value()), rule_df(t.get_value())))
        dot = always_redraw(lambda: Dot(axes.c2p(t.get_value(), rule_f(t.get_value())), radius=0.1, color=ACCENT))
        row = sign_row(axes, "f'(x)", [0, 1, 3, 4.5], [True, False, True], [1, 3])
        words = interval_words(axes, [0, 1, 3, 4.5], ["vokser", "avtar", "vokser"])
        lines = VGroup(guide(axes, 1, 5), guide(axes, 3, 1))
        top_tag = Text("toppunkt", font_size=24, color=ACCENT).next_to(axes.c2p(1, 5), UP, 0.25)
        # under the curve, left of the bottom point: clear of the tangent and of the right-hand column
        bottom_tag = Text("bunnpunkt", font_size=24, color=ACCENT).move_to(axes.c2p(2.1, 0.4))

        f = MathTex(r"f(x) = x^3 - 6x^2 + 9x + 1", font_size=38)
        states = {s: MathTex(rf"f'(x) {s} 0", font_size=48, color=ACCENT) for s in (">", "=", "<")}
        what = Text("f′(x) er stigningstallet til tangenten", font_size=26, color=MUTED)
        card = self.rule_card(40)
        meaning = VGroup(
            MathTex(r"+ \text{ til } - \;\Rightarrow\; \text{toppunkt}", font_size=38),
            MathTex(r"- \text{ til } + \;\Rightarrow\; \text{bunnpunkt}", font_size=38),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        col = column(f, what, states[">"], card, meaning, buff=0.45)
        for s in states.values():
            s.move_to(states[">"], aligned_edge=LEFT)
        readout = states[">"].copy()

        self.play(Create(axes), Create(graph), Write(f), FadeIn(what), run_time=1.5)
        self.add(line, dot)
        self.play(FadeIn(readout), FadeIn(row[0]), run_time=0.5)
        with self.voiceover(
            "f derivert er stigningstallet til tangenten. Se på tangenten mens den glir langs grafen. "
            f"{mark('up')}Her stiger grafen, og f derivert er positiv: heltrukken linje. "
            f"{mark('top')}På toppen er tangenten vannrett, og f derivert er null. "
            f"{mark('down')}Så synker grafen, f derivert er negativ, og linja blir stiplet. "
            f"{mark('bottom')}I bunnpunktet er tangenten vannrett igjen, {mark('up2')}og så stiger grafen."
        ):
            self.wait_until_bookmark("up")
            self.play(t.animate.set_value(1), Create(row[1][0]), FadeIn(words[0]), run_time=2.5, rate_func=linear)
            self.wait_until_bookmark("top")
            self.play(Transform(readout, states["="]), FadeIn(row[2][0]), Create(lines[0]), FadeIn(top_tag),
                      run_time=0.8)
            self.wait_until_bookmark("down")
            self.play(Transform(readout, states["<"]), run_time=0.4)
            self.play(t.animate.set_value(3), Create(row[1][1]), FadeIn(words[1]), run_time=3, rate_func=linear)
            self.wait_until_bookmark("bottom")
            self.play(Transform(readout, states["="]), FadeIn(row[2][1]), Create(lines[1]), FadeIn(bottom_tag),
                      run_time=0.8)
            self.wait_until_bookmark("up2")
            self.play(Transform(readout, states[">"]), run_time=0.4)
            self.play(t.animate.set_value(4.1), Create(row[1][2]), FadeIn(words[2]), run_time=1.6, rate_func=linear)
        with self.voiceover(
            f"{mark('rule')}Derfor leter vi etter topp- og bunnpunkter der f derivert er null. "
            f"{mark('top')}Går f derivert fra pluss til minus, er det et toppunkt. {mark('bottom')}Går den fra minus "
            "til pluss, er det et bunnpunkt."
        ):
            self.wait_until_bookmark("rule")
            self.play(FadeIn(card[0]), Write(card[1]))
            self.wait_until_bookmark("top")
            self.play(FadeIn(meaning[0], shift=RIGHT * 0.2), Indicate(top_tag, color=ACCENT))
            self.wait_until_bookmark("bottom")
            self.play(FadeIn(meaning[1], shift=RIGHT * 0.2), Indicate(bottom_tag, color=ACCENT))
        line.clear_updaters()
        dot.clear_updaters()
        self.clear()

        self.heading(1)
        axes = graph_axes([-2, 2, 1], [-4, 4, 2], [-1, 1], [-2, 2])
        graph = axes.plot(lambda x: x**3, x_range=[-1.58, 1.58], color=FG, stroke_width=5)
        flat = tangent(axes, 0, 0, 0, half=1.0)
        origin = Dot(axes.c2p(0, 0), radius=0.1, color=ACCENT)
        row = sign_row(axes, "f'(x)", [-2, 0, 2], [True, True], [0])
        words = interval_words(axes, [-2, 0, 2], ["vokser", "vokser"])
        f = MathTex(r"f(x) = x^3", r"\qquad f'(x) = 3x^2", font_size=40)
        note = Text("flater ut, men snur ikke", font_size=26, color=MUTED)
        how = VGroup(
            Text("Slik gjør du:", font_size=26, color=MUTED),
            Text("1  Deriver funksjonen", font_size=28),
            Text("2  Løs f′(x) = 0", font_size=28),
            Text("3  Sjekk fortegnet til f′ på hver side", font_size=28),
            Text("4  Regn ut funksjonsverdien", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        col = column(f, note, how, buff=0.5)
        with self.voiceover(
            "Men f derivert lik null er ikke nok. "
            f"{mark('cube')}Se på x i tredje. {mark('flat')}I null er tangenten vannrett, men grafen flater bare ut "
            f"og fortsetter oppover. {mark('row')}f derivert er tre x i andre, positiv på begge sider. Fortegnet "
            "skifter ikke, så det er verken topp- eller bunnpunkt."
        ):
            self.play(Create(axes), run_time=1)
            self.wait_until_bookmark("cube")
            self.play(Write(f[0]), Create(graph), run_time=1.5)
            self.wait_until_bookmark("flat")
            self.play(GrowFromCenter(origin), Create(flat), FadeIn(note))
            self.wait_until_bookmark("row")
            self.play(Write(f[1]), FadeIn(row[0]), FadeIn(row[2]))
            self.play(Create(row[1]), FadeIn(words), run_time=1.2)
        with self.voiceover(
            f"Derfor går du fram i fire steg. {mark('s1')}Deriver. {mark('s2')}Løs f derivert lik null. "
            f"{mark('s3')}Sjekk fortegnet på hver side av punktet. {mark('s4')}Og regn ut funksjonsverdien. "
            "Nå tar vi esken."
        ):
            self.play(FadeIn(how[0]))
            for i in (1, 2, 3, 4):
                self.wait_until_bookmark(f"s{i}")
                self.play(FadeIn(how[i], shift=RIGHT * 0.2), run_time=0.5)
        self.clear()

    # --- 2 · eksempel: eske uten lokk ------------------------------------------------------------

    def example(self):
        self.section(2)
        k = 0.28
        net_center = LEFT * 4.3 + UP * 0.75
        net = sheet(2, k).move_to(net_center)
        a, c = 6 * k, 4 * k
        side = MathTex(r"12", font_size=30, color=MUTED).next_to(net_center + UP * a, UP, 0.1)
        x_top = MathTex("x", font_size=30, color=ACCENT).next_to(net_center + np.array([-a + k, a, 0]), UP, 0.1)
        x_left = MathTex("x", font_size=30, color=ACCENT).next_to(net_center + np.array([-a, a - k, 0]), LEFT, 0.1)
        inner = MathTex(r"12 - 2x", font_size=30, color=ACCENT).next_to(net_center + DOWN * c, UP, 0.12)
        box = open_box(2, 0.34).move_to(LEFT * 4.3 + DOWN * 3.3, aligned_edge=DOWN)
        front = box[1]
        box_h = MathTex("x", font_size=30, color=ACCENT).next_to(front, LEFT, 0.12)
        box_s = MathTex(r"12 - 2x", font_size=30, color=ACCENT).next_to(front, DOWN, 0.1)
        fold = Arrow(net_center + DOWN * (a + 0.15), net_center + DOWN * (a + 0.85), buff=0, color=AXIS,
                     stroke_width=4)

        h = MathTex(r"\text{høyde} = x", font_size=38)
        b = MathTex(r"\text{bunn} = (12 - 2x) \cdot (12 - 2x)", font_size=38)
        v0 = MathTex(r"V(x) =", r"x(12 - 2x)^2", font_size=42)
        v1 = MathTex(r"=", r"x(144 - 48x + 4x^2)", font_size=42)
        v2 = MathTex(r"=", r"4x^3 - 48x^2 + 144x", font_size=42)
        vs = self.stack(v0, v1, v2)
        dom = VGroup(MathTex(r"12 - 2x > 0", font_size=36, color=MUTED),
                     MathTex(r"\Rightarrow\ \ 0 < x < 6", font_size=40)).arrange(RIGHT, buff=0.3)
        col = column(h, b, vs, dom, buff=0.45, y=0.0)
        v_box = SurroundingRectangle(v0, color=ACCENT, buff=0.12, corner_radius=0.06)
        with self.voiceover(
            f"{mark('x')}La x være siden i kvadratene du klipper bort. {mark('h')}Når du bretter opp, blir høyden x. "
            f"{mark('b')}Bunnen blir et kvadrat med side tolv minus to x, for du mister x på hver side. "
            f"{mark('V')}Volumet er grunnflate ganger høyde: x ganger tolv minus to x, i andre. "
            f"{mark('dom')}Siden i bunnen må være positiv, så x ligger mellom null og seks."
        ):
            self.play(FadeIn(net), FadeIn(side), run_time=1)
            self.wait_until_bookmark("x")
            self.play(FadeIn(x_top), FadeIn(x_left), Indicate(net[1], color=ACCENT))
            self.wait_until_bookmark("h")
            self.play(GrowArrow(fold), FadeIn(box), FadeIn(box_h), Write(h))
            self.wait_until_bookmark("b")
            self.play(FadeIn(inner), FadeIn(box_s), Write(b))
            self.wait_until_bookmark("V")
            self.play(Write(v0), run_time=1.5)
            self.play(Create(v_box))
            self.wait_until_bookmark("dom")
            self.play(Write(dom))
        with self.voiceover(
            f"{mark('exp')}Før vi deriverer, ganger vi ut parentesen, {mark('mult')}og så ganger vi med x."
        ):
            self.wait_until_bookmark("exp")
            self.play(Write(v1), run_time=1.5)
            self.wait_until_bookmark("mult")
            self.play(Write(v2), run_time=1.5)
        self.clear()

        self.heading(2)
        axes, names = self.box_axes()
        graph = axes.plot(volume, x_range=[0, 6], color=FG, stroke_width=5)
        row = sign_row(axes, "V'(x)", [0, 2, 6], [True, False], [2, 6])
        words = interval_words(axes, [0, 2, 6], ["vokser", "avtar"])
        top = Dot(axes.c2p(2, 128), radius=0.11, color=ACCENT)
        top_tag = MathTex(r"(2,\ 128)", font_size=32, color=ACCENT).next_to(top, UR, 0.08)
        top_line = guide(axes, 2, 128)

        v = MathTex(r"V(x) = 4x^3 - 48x^2 + 144x", font_size=38)
        d0 = MathTex(r"V'(x) =", r"12x^2 - 96x + 144", font_size=40)
        d1 = MathTex(r"=", r"12(x^2 - 8x + 12)", font_size=40)
        d2 = MathTex(r"=", r"12(x - 2)(x - 6)", font_size=40)
        ds = self.stack(d0, d1, d2, buff=0.2)
        zeros = MathTex(r"x = 2 \quad \text{eller} \quad x = 6", font_size=40)
        six = Text("x = 6 gir ingen bunn: ikke i 0 < x < 6", font_size=24, color=MUTED)
        col = column(v, step("1  Deriver", ds), step("2  Løs V′(x) = 0", zeros, six), buff=0.5, y=0.2)
        with self.voiceover(
            f"{mark('d')}Steg én: deriver. Vi får tolv x i andre minus nittiseks x pluss hundre og førtifire. "
            f"{mark('fac')}Sett tolv utenfor, {mark('fac2')}og faktoriser resten: x minus to, ganger x minus seks. "
            f"{mark('zero')}Steg to: V derivert er null når x er to og når x er seks. {mark('six')}Men x lik seks gir "
            "ingen bunn. Den kommer vi tilbake til."
        ):
            self.play(Create(axes), FadeIn(names), Write(v), run_time=1.5)
            self.wait_until_bookmark("d")
            self.play(FadeIn(col[1][0]), Write(d0), run_time=1.5)
            self.wait_until_bookmark("fac")
            self.play(Write(d1))
            self.wait_until_bookmark("fac2")
            self.play(Write(d2), run_time=1.5)
            self.wait_until_bookmark("zero")
            self.play(FadeIn(col[2][0]), Write(zeros), FadeIn(row[0]), FadeIn(row[2]))
            self.wait_until_bookmark("six")
            self.play(FadeIn(six))

        tests = VGroup(
            MathTex(r"V'(1) = 12 \cdot (-1) \cdot (-5) = 60 > 0", font_size=36),
            MathTex(r"V'(3) = 12 \cdot 1 \cdot (-3) = -36 < 0", font_size=36),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        verdict = MathTex(r"+ \text{ til } - \;\Rightarrow\; \text{toppunkt i } x = 2", font_size=38)
        value = MathTex(r"V(2) = 2 \cdot 8^2 = 128", font_size=40)
        answer = MathTex(r"\text{Størst volum: } 128\ \text{cm}^3", font_size=42)
        col2 = column(step("3  Sjekk fortegnet", tests, verdict), step("4  Regn ut volumet", value), answer,
                      buff=0.5, y=0.2)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.2, corner_radius=0.08)
        with self.voiceover(
            f"{mark('s3')}Steg tre: sjekk fortegnet rundt x lik to. V derivert av én er seksti, positivt. "
            f"{mark('neg')}V derivert av tre er minus trettiseks, negativt. {mark('top')}Fra pluss til minus: x lik "
            f"to gir et toppunkt. {mark('s4')}Steg fire: V av to er to ganger åtte i andre, altså hundre og "
            f"tjueåtte. {mark('ans')}Det største volumet er hundre og tjueåtte kubikkcentimeter. "
            f"{mark('graph')}Grafen bekrefter det."
        ):
            self.play(FadeOut(col), run_time=0.5)
            self.wait_until_bookmark("s3")
            self.play(FadeIn(col2[0][0]), Write(tests[0]), Create(row[1][0]), FadeIn(words[0]))
            self.wait_until_bookmark("neg")
            self.play(Write(tests[1]), Create(row[1][1]), FadeIn(words[1]))
            self.wait_until_bookmark("top")
            self.play(Write(verdict))
            self.wait_until_bookmark("s4")
            self.play(FadeIn(col2[1][0]), Write(value))
            self.wait_until_bookmark("ans")
            self.play(Write(answer), Create(answer_box))
            self.wait_until_bookmark("graph")
            self.play(Create(graph), run_time=1.8)
            self.play(Create(top_line), GrowFromCenter(top), FadeIn(top_tag))
        self.wait(1)
        self.clear()

    # --- 3 · vanlige feil ----------------------------------------------------------------------

    def mistakes(self):
        self.section(3)
        axes, names = self.box_axes()
        graph = axes.plot(volume, x_range=[0, 6], color=FG, stroke_width=5)
        top = Dot(axes.c2p(2, 128), radius=0.11, color=ACCENT)
        to_x = DashedLine(axes.c2p(2, 128), axes.c2p(2, 0), color=ACCENT, stroke_width=3, dash_length=0.1)
        to_y = DashedLine(axes.c2p(2, 128), axes.c2p(0, 128), color=ACCENT, stroke_width=3, dash_length=0.1)
        x_tag = Text("hvor", font_size=24, color=ACCENT).next_to(axes.c2p(2, 0), UR, 0.12)
        v_tag = Text("hvor mye", font_size=24, color=ACCENT).next_to(axes.c2p(0, 128), LEFT, 0.15)

        ask = Text("Hvor stort er det største volumet?", font_size=28, color=MUTED)
        wrong = MathTex(r"\text{Svar: } x = 2", font_size=44, color=RED)
        right = VGroup(
            MathTex(r"V(2) = 2 \cdot 8^2 = 128", font_size=42, color=GREEN),
            MathTex(r"\text{Svar: } 128\ \text{cm}^3", font_size=44, color=GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        col = column(ask, wrong, right, buff=0.6)
        with self.voiceover(
            "Den første feilen er å svare med x. "
            f"{mark('q')}Oppgaven spør hvor stort det største volumet er. {mark('w')}Mange finner x lik to og stopper "
            f"der. {mark('x')}Men to er bare hvor mye du klipper. {mark('r')}Volumet er V av to, hundre og tjueåtte "
            f"kubikkcentimeter. {mark('graph')}x-verdien sier hvor toppen ligger, og y-verdien hvor høy den er."
        ):
            self.play(Create(axes), FadeIn(names), Create(graph), run_time=1.5)
            self.wait_until_bookmark("q")
            self.play(FadeIn(ask))
            self.wait_until_bookmark("w")
            self.play(Write(wrong), GrowFromCenter(top), Create(to_x), FadeIn(x_tag))
            self.wait_until_bookmark("x")
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("r")
            self.play(Write(right))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("graph")
            self.play(Create(to_y), FadeIn(v_tag))
        self.clear()

        self.heading(3)
        axes, names = self.box_axes(7.5)
        inside = axes.plot(volume, x_range=[0, 6], color=FG, stroke_width=5)
        outside = DashedVMobject(axes.plot(volume, x_range=[6, 7.3], color=AXIS, stroke_width=4), num_dashes=10)
        out_note = Text("utenfor\ngyldighetsområdet", font_size=20, color=MUTED, line_spacing=1.0)
        out_note.next_to(axes.c2p(6.7, 50), UP, 0.1)
        row = sign_row(axes, "V'(x)", [0, 2, 6, 7.5], [True, False, True], [2, 6])
        top = Dot(axes.c2p(2, 128), radius=0.11, color=ACCENT)
        low = Dot(axes.c2p(6, 0), radius=0.11, color=RED)
        start = Dot(axes.c2p(0, 0), radius=0.11, color=RED)

        wrong = VGroup(
            MathTex(r"V'(6) = 0", font_size=42, color=RED),
            MathTex(r"\Rightarrow\ x = 6 \text{ gir størst volum?}", font_size=42, color=RED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        check = MathTex(r"V(6) = 6 \cdot 0^2 = 0", font_size=40)
        right = VGroup(
            MathTex(r"x = 6:\ - \text{ til } + \;\Rightarrow\; \text{bunnpunkt}", font_size=38, color=GREEN),
            MathTex(r"\text{Endepunkter: } V(0) = V(6) = 0", font_size=38, color=GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        col = column(wrong, check, right, buff=0.6)
        with self.voiceover(
            "Den andre feilen er å tro at hver løsning av V derivert lik null er et toppunkt. "
            f"{mark('w')}x lik seks gir også V derivert lik null. {mark('v')}Men V av seks er null. Da er det ingen "
            f"eske. {mark('sign')}Rundt x lik seks går V derivert fra minus til pluss, så det er et bunnpunkt. "
            f"{mark('ends')}Sjekk også endepunktene, null og seks. Der er volumet null, så hundre og tjueåtte er det "
            "største."
        ):
            self.play(Create(axes), FadeIn(names), Create(inside), run_time=1.5)
            self.play(Create(outside), FadeIn(out_note), GrowFromCenter(top))
            self.wait_until_bookmark("w")
            self.play(Write(wrong))
            self.wait_until_bookmark("v")
            self.play(Write(check), GrowFromCenter(low))
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("sign")
            self.play(FadeIn(row[0]), FadeIn(row[2]), Create(row[1]), run_time=1.2)
            self.play(Write(right[0]))
            self.wait_until_bookmark("ends")
            self.play(Write(right[1]), GrowFromCenter(start), Indicate(low, color=RED, scale_factor=1.5))
            self.play(Flash(top, color=ACCENT, line_length=0.25))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
        self.clear()

    # --- 4 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(4)

        def source():
            return VGroup(
                Text("Eksamen 1T vår 2025 · Del 2 · Oppgave 5", font_size=30, color=ACCENT),
                Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
            ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.25)

        # Word for word from the task (bokmål, PDF page 20).
        credit = source()
        p1 = MarkupText("Isabel er industridesigner. Hun arbeider med et design på bokser med form som\nsylindre.",
                        font_size=26)
        formulas = VGroup(
            MarkupText("Formel for å regne ut volumet av en boks med\nradius <i>r</i> og høyde <i>h</i>", font_size=24),
            MathTex(r"V = \pi \cdot r^2 \cdot h", font_size=36),
            MarkupText("Formel for å regne ut arealet av overflaten av\nboksen", font_size=24),
            MathTex(r"O = \pi \cdot r^2 + 2 \cdot \pi \cdot r \cdot h", font_size=36),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        formulas[1].shift(RIGHT * 2.0)
        formulas[3].shift(RIGHT * 2.0)
        formulas[2].shift(DOWN * 0.2)
        formulas[3].shift(DOWN * 0.2)
        tin = cylinder().next_to(formulas, RIGHT, 1.0)
        inner = VGroup(formulas, tin)
        frame = SurroundingRectangle(inner, color=FG, stroke_width=2, buff=0.3)
        p2 = MarkupText("Isabel lurer på hvor stor radius hun bør velge og hvor høye boksene må være, når hver\n"
                        "boks skal ha", font_size=26)
        bullets = VGroup(
            VGroup(MarkupText("•   et volum <i>V</i> på", font_size=26), MathTex(r"450\ \text{cm}^3", font_size=34)
                   ).arrange(RIGHT, buff=0.15),
            MarkupText("•   minst mulig overflate <i>O</i>", font_size=26),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        bullets[0][1].align_to(bullets[0][0], DOWN).shift(DOWN * 0.02)
        task = VGroup(p1, VGroup(frame, inner), p2, bullets).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        bullets.shift(RIGHT * 1.2)
        fit(task, config.frame_width - 1.4)
        if task.height > 5.3:  # room between the credit and the bottom edge
            task.height = 5.3
        task.next_to(credit, DOWN, 0.3)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra 1T våren 2025, del to. "
            f"{mark('task')}Isabel er industridesigner, og lager bokser formet som sylindre. {mark('f')}Her er "
            "formlene for volum og overflate. Overflaten har bare én sirkel, bunnen, så boksene har ikke lokk. "
            f"{mark('need')}Hver boks skal romme fire hundre og femti kubikkcentimeter, med minst mulig overflate."
        ):
            self.play(FadeIn(credit))
            self.wait_until_bookmark("task")
            self.play(Write(p1), run_time=1.5)
            self.wait_until_bookmark("f")
            self.play(Create(frame), FadeIn(inner), run_time=1.2)
            self.wait_until_bookmark("need")
            self.play(Write(p2), FadeIn(bullets), run_time=2)
        self.clear()

        self.heading(4)
        credit = source()
        p3 = VGroup(
            MarkupText("Isabel ser at når hun har gitt volum og radius, kan hun regne ut høyden ved å bruke",
                       font_size=26),
            VGroup(MarkupText("formelen", font_size=26), MathTex(r"V = \pi \cdot r^2 \cdot h", font_size=34)
                   ).arrange(RIGHT, buff=0.2),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        a = Text("a)  …", font_size=26, color=MUTED)
        p4 = MarkupText("Isabel ønsker å lage en modell som viser overflaten av ulike bokser hun kan lage ved\n"
                        "å endre radius.", font_size=26)
        b = MarkupText("b)  Sett opp et funksjonsuttrykk Isabel kan bruke, og lag en grafisk framstilling som\n"
                       "      viser sammenhengen mellom radius og overflate.", font_size=26)
        c = MarkupText("c)  Hvor stor må radius i boksene være for at overflaten skal bli minst mulig?\n"
                       "      Hvor stor blir overflaten da?", font_size=26)
        bc = VGroup(b, c).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        task = VGroup(p3, a, p4, bc).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        fit(task, config.frame_width - 1.6).next_to(credit, DOWN, 0.5)
        bc_frame = SurroundingRectangle(bc, color=LINE, buff=0.25, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        with self.voiceover(
            f"{mark('h')}Høyden regner hun ut fra volumformelen. {mark('b')}I b skal du sette opp et funksjonsuttrykk "
            f"for overflaten og tegne grafen. {mark('c')}Og i c: Hvor stor må radius være for at overflaten blir "
            "minst mulig, og hvor stor blir den da? Sett gjerne videoen på pause og prøv selv."
        ):
            self.play(FadeIn(credit), Write(p3), run_time=1.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(a), Write(p4), FadeIn(bc_frame), Write(b), run_time=2)
            self.wait_until_bookmark("c")
            self.play(Write(c), run_time=1.5)
        self.wait(1)
        self.clear()

        # b): the function and its graph
        self.heading(4)
        axes = graph_axes([0, 10, 1], [0, 700, 100], [2, 4, 6, 8, 10], [200, 400, 600])
        names = axis_names(axes, r"r\ (\text{cm})", r"O\ (\text{cm}^2)")
        graph = axes.plot(surface, x_range=[1.35, 10, 0.02], color=FG, stroke_width=5)
        h0 = MathTex(r"\pi r^2 h = 450", font_size=40)
        h1 = MathTex(r"h = \frac{450}{\pi r^2}", font_size=40)
        o0 = MathTex(r"O(r) =", r"\pi r^2 + 2\pi r \cdot \frac{450}{\pi r^2}", font_size=40)
        o1 = MathTex(r"=", r"\pi r^2 + \frac{900}{r}", font_size=44)
        os_ = self.stack(o0, o1, buff=0.3)
        pos = MathTex(r"r > 0", font_size=36, color=MUTED)
        col = column(step("b)  Høyden", h0, h1), step("Sett inn i formelen for overflaten", os_), pos, buff=0.5, y=0.0)
        o_box = SurroundingRectangle(o1, color=ACCENT, buff=0.15, corner_radius=0.08)
        with self.voiceover(
            f"{mark('h')}Først høyden. Pi r i andre h skal være fire hundre og femti, {mark('h1')}så h er fire hundre "
            f"og femti delt på pi r i andre. {mark('sub')}Sett det inn i formelen for overflaten. "
            f"{mark('cancel')}I det siste leddet forkorter vi pi og én r, og får ni hundre delt på r. "
            f"{mark('graph')}Grafen synker bratt, har et bunnpunkt, og stiger igjen."
        ):
            self.play(Create(axes), FadeIn(names), run_time=1)
            self.wait_until_bookmark("h")
            self.play(FadeIn(col[0][0]), Write(h0))
            self.wait_until_bookmark("h1")
            self.play(Write(h1))
            self.wait_until_bookmark("sub")
            self.play(FadeIn(col[1][0]), Write(o0), run_time=1.5)
            self.wait_until_bookmark("cancel")
            self.play(Write(o1), FadeIn(pos), run_time=1.5)
            self.play(Create(o_box))
            self.wait_until_bookmark("graph")
            self.play(Create(graph), run_time=2)

        # c): O'(r) = 0, by hand
        target = MathTex(r"O(r) = \pi r^2 + \frac{900}{r}", font_size=38)
        hint = MathTex(r"\frac{900}{r} = 900 \cdot r^{-1}", font_size=34, color=MUTED)
        e0 = MathTex(r"O'(r) = 2\pi r - \frac{900}{r^2}", font_size=40)
        e1 = MathTex(r"O'(r) = 0:\quad 2\pi r = \frac{900}{r^2}", font_size=40)
        e2 = MathTex(r"2\pi r^3 = 900", font_size=40)
        e3 = MathTex(r"\Rightarrow\quad r^3 = \frac{450}{\pi}", font_size=40)
        e4 = MathTex(r"r = \sqrt[3]{\frac{450}{\pi}} \approx 5{,}23", font_size=40)
        col2 = column(target, step("c)  Deriver", hint, e0), e1, VGroup(e2, e3).arrange(RIGHT, buff=0.4), e4,
                      buff=0.4, y=0.0)
        r_box = SurroundingRectangle(e4, color=ACCENT, buff=0.12, corner_radius=0.06)
        with self.voiceover(
            f"Nå oppgave c. {mark('d')}Deriver. Pi r i andre gir to pi r. {mark('inv')}Ni hundre delt på r er ni "
            "hundre ganger r opphøyd i minus én, så den deriverte er minus ni hundre delt på r i andre. "
            f"{mark('zero')}Sett O derivert lik null, {mark('mult')}og gang med r i andre: to pi r i tredje er ni "
            f"hundre. {mark('div')}Del på to pi. {mark('root')}Tredjeroten gir r omtrent lik fem komma to tre. På "
            "del to kan du bruke CAS, men det går fint for hånd også."
        ):
            self.play(FadeOut(col), FadeOut(o_box), FadeIn(target), run_time=0.8)
            self.wait_until_bookmark("d")
            self.play(FadeIn(col2[1][0]))
            self.wait_until_bookmark("inv")
            self.play(Write(hint))
            self.play(Write(e0))
            self.wait_until_bookmark("zero")
            self.play(Write(e1))
            self.wait_until_bookmark("mult")
            self.play(Write(e2))
            self.wait_until_bookmark("div")
            self.play(Write(e3))
            self.wait_until_bookmark("root")
            self.play(Write(e4))
            self.play(Create(r_box))

        low = Dot(axes.c2p(R0, surface(R0)), radius=0.11, color=ACCENT)
        low_tag = MathTex(r"\approx 258", font_size=32, color=ACCENT).next_to(low, UP, 0.2)
        low_line = guide(axes, R0, surface(R0))
        r_tag = MathTex(r"5{,}23", font_size=26, color=ACCENT).next_to(axes.c2p(R0, 0), UP, 0.12).shift(RIGHT * 0.3)
        row = sign_row(axes, "O'(r)", [0, R0, 10], [False, True], [R0])
        words = interval_words(axes, [0, R0, 10], ["avtar", "vokser"])
        tests = VGroup(
            MathTex(r"O'(4) = 8\pi - 56{,}25 \approx -31{,}1 < 0", font_size=36),
            MathTex(r"O'(6) = 12\pi - 25 \approx 12{,}7 > 0", font_size=36),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        verdict = MathTex(r"- \text{ til } + \;\Rightarrow\; \text{bunnpunkt}", font_size=38)
        value = MathTex(r"O(5{,}23) = \pi \cdot 5{,}23^2 + \frac{900}{5{,}23} \approx 258", font_size=36)
        answer = VGroup(
            MathTex(r"\text{Radius: } r \approx 5{,}2\ \text{cm}", font_size=40),
            MathTex(r"\text{Overflate: } O \approx 258\ \text{cm}^2", font_size=40),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        bonus = MathTex(r"h = \frac{450}{\pi r^2} \approx 5{,}2\ \text{cm} = r", font_size=34, color=MUTED)
        col3 = column(step("Sjekk fortegnet", tests, verdict), value, answer, bonus, buff=0.45, y=0.0)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.2, corner_radius=0.08)
        with self.voiceover(
            f"{mark('sign')}Er det et bunnpunkt? O derivert av fire er negativ, og O derivert av seks er positiv. "
            f"{mark('row')}Fra minus til pluss: bunnpunkt. {mark('O')}O av fem komma to tre er omtrent to hundre og "
            f"femtiåtte. {mark('ans')}Radius bør være omtrent fem komma to centimeter, og overflaten blir omtrent to "
            f"hundre og femtiåtte kvadratcentimeter. {mark('h')}Morsomt nok blir høyden også fem komma to: den beste "
            "boksen er like høy som radien."
        ):
            self.play(FadeOut(VGroup(col2, r_box)), run_time=0.6)
            self.wait_until_bookmark("sign")
            self.play(FadeIn(col3[0][0]), Write(tests), run_time=1.5)
            self.wait_until_bookmark("row")
            self.play(Write(verdict), FadeIn(row[0]), FadeIn(row[2]), Create(row[1]), FadeIn(words),
                      Create(low_line), FadeIn(r_tag))
            self.wait_until_bookmark("O")
            self.play(Write(value), GrowFromCenter(low), FadeIn(low_tag))
            self.wait_until_bookmark("ans")
            self.play(Write(answer), Create(answer_box))
            self.wait_until_bookmark("h")
            self.play(FadeIn(bonus, shift=UP * 0.15))
        self.clear()

    # --- 5 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(5)
        card = self.rule_card(56).shift(UP * 1.5)
        recap = VGroup(
            Text("1. f′(x) = 0: tangenten er vannrett", font_size=28),
            Text("2. + til − gir toppunkt, − til + gir bunnpunkt", font_size=28),
            Text("3. Sjekk gyldighetsområdet og endepunktene", font_size=28),
            Text("4. Svar på spørsmålet: regn ut funksjonsverdien", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(card, DOWN, 0.55)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        fit(more, config.frame_width - 1)
        with self.voiceover(
            "Kort oppsummert: i et topp- eller bunnpunkt er tangenten vannrett, så den deriverte er null. Sjekk "
            "alltid fortegnet: fra pluss til minus er toppunkt, fra minus til pluss er bunnpunkt. Pass på "
            "gyldighetsområdet og endepunktene, og svar på det oppgaven spør om. "
            f"{mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel Lærings "
            "pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(card[0]), Write(card[1]))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)

"""Tangent gjennom et gitt punkt · Matematikk R1 · Funksjonsdrøfting og optimering · Optimering og tangenter.

Content: server/knowledge_base/r1/funksjonsdrofting/optimering-og-tangenter.md, rule «Tangent gjennom et gitt
punkt (p, q) (løs for t)», with the rule «Tangenten i (t, f(t))» and the key point on a tangent through origo.
The video uses the KB's names: t for the unknown tangency point, (p, q) for the given point.
Exam task: Eksamen R1 vår 2026 (REA3056, LK20), del 2, oppgave 5, Utdanningsdirektoratet, PDF page 21 (bokmål).
The solutions are our own. Every step was checked with sympy: f(x) = x² and P(1, −3): f(1) = 1 ≠ −3,
f'(t) = 2t, tangent y = 2t(x − t) + t², −3 = 2t(1 − t) + t² = 2t − t² ⇔ t² − 2t − 3 = (t − 3)(t + 1) = 0,
t = 3 or t = −1; t = 3: f(3) = 9, f'(3) = 6, y = 6(x − 3) + 9 = 6x − 9; t = −1: f(−1) = 1, f'(−1) = −2,
y = −2(x + 1) + 1 = −2x − 1; both give −3 at x = 1, and x² minus each line is a square, (x − 3)² and (x + 1)²;
mistake 1: f'(1) = 2, y + 3 = 2(x − 1) ⇔ y = 2x − 5, x² − 2x + 5 = 0 has discriminant −16 (the line never meets
the graph), the tangent at (1, 1) is y = 2x − 1; mistake 2: Q(0, 1) gives 1 = 2t(0 − t) + t² = −t², no real t;
exam: f(x) = e^(2x), f'(x) = 2e^(2x), tangent y = 2e^(2t)(x − t) + e^(2t), x = y = 0 gives
0 = e^(2t)(1 − 2t), only t = 1/2, f(1/2) = e, f'(1/2) = 2e, tangent y = 2e(x − 1/2) + e = 2ex.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 ./render.sh scenes/r1/optimering-og-tangenter/tangent_gjennom_et_gitt_punkt.py TangentGjennomPunkt
Both passes:           ./render.sh scenes/r1/optimering-og-tangenter/tangent_gjennom_et_gitt_punkt.py TangentGjennomPunkt [preview|final]
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, BG, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

TITLE = "Hvordan finner du en tangent gjennom et punkt utenfor grafen? | R1 matematikk"
# The rule as the KB writes it. Parts 0 and 4 are q and p, the given point.
RULE = ("q", "=", "f'(t)", "(", "p", "- t)", "+", "f(t)")
TANGENT = ("y", "=", "f'(t)", "(", "x", "- t)", "+", "f(t)")
TOPIC_URL = "enkellaering.no/pensum/r1/funksjonsdrofting/optimering-og-tangenter"
AGENDA = [
    "Ideen bak metoden",
    "Et eksempel steg for steg",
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


def line_in(axes: Axes, m: float, b: float, color=ACCENT, width: float = 5) -> Line:
    """The line y = mx + b, cut to the axes' x and y range."""
    (x0, x1), (y0, y1) = axes.x_range[:2], axes.y_range[:2]
    if m:
        lo, hi = sorted(((y0 - b) / m, (y1 - b) / m))
        x0, x1 = max(x0, lo), min(x1, hi)
    return Line(axes.c2p(x0, m * x0 + b), axes.c2p(x1, m * x1 + b), color=color, stroke_width=width)


def tangent(axes: Axes, t: float, color=ACCENT) -> Line:
    """The tangent to y = x² in (t, t²): y = 2t·x − t²."""
    return line_in(axes, 2 * t, -t * t, color)


def parabola_axes() -> tuple[Axes, Mobject, Dot, Mobject]:
    """f(x) = x² and P(1, −3) on the left half of the screen."""
    axes = Axes(
        x_range=[-3, 4, 1], y_range=[-4, 10, 2], x_length=6, y_length=5.4,
        axis_config={"color": AXIS, "tip_width": 0.18, "tip_height": 0.18},
    ).shift(LEFT * 3.4 + DOWN * 0.45)
    axes.x_axis.add_numbers([-2, -1, 1, 2, 3], font_size=22)
    axes.y_axis.add_numbers([-2, 2, 4, 6, 8], font_size=22)
    graph = axes.plot(lambda x: x * x, x_range=[-3, 10**0.5, 0.02], color=FG, stroke_width=5)
    label = MathTex(r"f(x) = x^2", font_size=36).next_to(axes.c2p(-3, 9), RIGHT, 0.5)
    p = Dot(axes.c2p(1, -3), radius=0.11, color=FG).set_z_index(2)
    return axes, graph, p, label


def p_label(p: Dot, nudge=UP * 0.12) -> Mobject:
    """Right of P, nudged up off the tangent y = −2x − 1 (or down off another line through P)."""
    return MathTex(r"P(1,\ -3)", font_size=32).next_to(p, RIGHT, 0.15).shift(nudge)


class TangentGjennomPunkt(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.idea()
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

    def panel(self, *rows: Mobject, gaps: tuple[int, ...] = ()) -> VGroup:
        """Rows stacked on the right half; an extra gap above each row index in gaps."""
        group = VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        for i in gaps:
            for row in rows[i:]:
                row.shift(DOWN * 0.15)
        fit(group, 6.2).move_to(RIGHT * 3.5 + DOWN * 0.35)
        return group

    # --- intro: a point below the parabola with two tangents through it, then the agenda ------

    def intro(self):
        axes, graph, p, f_label = parabola_axes()
        pl = p_label(p)
        lines = VGroup(tangent(axes, -1), tangent(axes, 3))
        touch = VGroup(*(Dot(axes.c2p(t, t * t), radius=0.1, color=ACCENT) for t in (-1, 3)))
        question = MathTex(r"y = \,?", font_size=40, color=ACCENT).next_to(axes.c2p(-2.9, -2.6), RIGHT, 0)

        title = fit(Text("Tangent gjennom et punkt", font_size=56, weight=BOLD), 6.2)
        sub = fit(Text("Matematikk R1 · Funksjonsdrøfting og optimering", font_size=26, color=MUTED), 6.2)
        formula = MathTex(*RULE, font_size=50)
        card = SurroundingRectangle(formula, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, formula)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(axes, graph, f_label, p, pl, right, brand)

        with self.voiceover(
            "Punktet P, én, minus tre, ligger under grafen til f av x lik x i andre. "
            f"{mark('t')}Likevel går det to tangenter til grafen gjennom P. {mark('q')}Hvordan finner du "
            "likningene for dem? Du kan ikke bare derivere i x lik én, for P ligger ikke på grafen. "
            f"{mark('idea')}Trikset er å la tangeringspunktet være ukjent, og kreve at tangenten går gjennom P. "
            f"{mark('rule')}Da får du én likning med én ukjent."
        ):
            self.play(Flash(p, color=ACCENT, line_length=0.25), run_time=0.8)
            self.wait_until_bookmark("t")
            self.play(Create(lines), run_time=1.5)
            self.wait_until_bookmark("q")
            self.play(FadeIn(question))
            self.wait_until_bookmark("idea")
            self.play(LaggedStart(*(GrowFromCenter(d) for d in touch), lag_ratio=0.4))
            self.wait_until_bookmark("rule")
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
            f"I denne videoen ser vi først {mark('r1')}ideen bak metoden. {mark('r2')}Så regner vi eksempelet "
            f"steg for steg, {mark('r3')}ser på de to vanligste feilene, {mark('r4')}løser en ekte "
            f"eksamensoppgave, {mark('r5')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(axes, graph, f_label, p, pl, lines, touch, question, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · ideen ----------------------------------------------------------------------------

    def idea(self):
        self.section(1)
        axes, graph, p, f_label = parabola_axes()
        pl = p_label(p)
        on = Dot(axes.c2p(1, 1), radius=0.09, color=MUTED)
        drop = DashedLine(axes.c2p(1, 1), axes.c2p(1, -3), color=MUTED, dash_length=0.08)
        off = VGroup(
            MathTex(r"f(1) = 1 \neq -3", font_size=44),
            Text("P ligger ikke på grafen", font_size=28, color=MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        hits = VGroup(
            MathTex(r"\text{to tangenter gjennom } P", font_size=40, color=ACCENT),
        )
        VGroup(off, hits).arrange(DOWN, aligned_edge=LEFT, buff=0.9).move_to(RIGHT * 3.5 + DOWN * 0.2)

        tr = ValueTracker(-2.6)
        moving = always_redraw(lambda: tangent(axes, tr.get_value()))
        mdot = always_redraw(lambda: Dot(axes.c2p(tr.get_value(), tr.get_value() ** 2), radius=0.1, color=ACCENT))
        kept = VGroup(tangent(axes, -1), tangent(axes, 3))
        with self.voiceover(
            "Hvorfor går det ikke an å derivere i x lik én? "
            f"{mark('off')}Fordi f av én er én, ikke minus tre. P ligger under grafen, og tangentene berører "
            f"grafen et helt annet sted. {mark('slide')}Tenk deg at du flytter et punkt langs grafen, og tegner "
            f"tangenten der. Tangenten følger med. {mark('hit1')}Her går den gjennom P. "
            f"{mark('go')}Flytter du videre, bommer tangenten på P en stund, {mark('hit2')}men her treffer den igjen. "
            f"{mark('two')}Det finnes altså to punkter på grafen der tangenten går gjennom P. "
            "Dem skal vi finne med regning."
        ):
            self.play(Create(axes), Create(graph), FadeIn(f_label), GrowFromCenter(p), FadeIn(pl), run_time=1.2)
            self.wait_until_bookmark("off")
            self.play(GrowFromCenter(on), Create(drop), Write(off[0]))
            self.play(FadeIn(off[1]))
            self.wait_until_bookmark("slide")
            self.play(FadeOut(drop), FadeOut(on), Create(moving), GrowFromCenter(mdot))
            self.play(tr.animate.set_value(-1), run_time=4, rate_func=smooth)
            self.wait_until_bookmark("hit1")
            self.add(kept[0])
            self.play(Flash(p, color=ACCENT, line_length=0.25), run_time=0.8)
            self.wait_until_bookmark("go")
            self.play(tr.animate.set_value(3), run_time=3.5, rate_func=smooth)
            self.wait_until_bookmark("hit2")
            self.add(kept[1])
            self.play(Flash(p, color=ACCENT, line_length=0.25), run_time=0.8)
            self.wait_until_bookmark("two")
            moving.clear_updaters()
            mdot.clear_updaters()
            touch = VGroup(*(Dot(axes.c2p(t, t * t), radius=0.1, color=ACCENT) for t in (-1, 3)))
            self.play(FadeOut(moving), FadeOut(mdot), FadeIn(touch), Write(hits))
        self.clear()

        self.heading(1)
        names = VGroup(
            VGroup(Text("tangeringspunkt", font_size=28, color=MUTED), MathTex(r"(t,\ f(t))", font_size=44)),
            VGroup(Text("gitt punkt", font_size=28, color=MUTED), MathTex(r"(p,\ q)", font_size=44, color=ACCENT)),
        )
        for n in names:
            n.arrange(DOWN, buff=0.15)
        names.arrange(RIGHT, buff=2.2).move_to(UP * 2.0)
        tan = MathTex(*TANGENT, font_size=60).move_to(UP * 0.45)
        tan_note = Text("tangenten i t", font_size=24, color=MUTED).next_to(tan, RIGHT, 0.5)
        old = MathTex(r"y = f'(a)(x - a) + f(a)", font_size=60, color=MUTED).move_to(tan)
        old_note = Text("fra 1T", font_size=24, color=MUTED).next_to(old, RIGHT, 0.5)
        rule = MathTex(*RULE, font_size=60).move_to(DOWN * 1.55)
        for part in (rule[0], rule[4]):
            part.set_color(ACCENT)
        arrow = Arrow(tan.get_bottom(), rule.get_top(), color=AXIS, buff=0.15)
        sub = MathTex(r"x = p,\ \ y = q", font_size=36, color=ACCENT).next_to(arrow, RIGHT, 0.3)
        box = SurroundingRectangle(rule, color=ACCENT, buff=0.25, corner_radius=0.1)
        solve = Text("Løs for t. Hver løsning gir én tangent.", font_size=30).next_to(box, DOWN, 0.45)
        with self.voiceover(
            "Nå til regningen. Formelen for tangenten i et punkt på grafen kjenner du fra 1T, og den har sin egen "
            f"video. {mark('t')}Her kaller vi tangeringspunktet t, f av t, fordi vi ennå ikke vet hvor det ligger. "
            f"{mark('tan')}Tangenten der er y lik f derivert av t, ganger x minus t, pluss f av t. "
            f"{mark('pq')}Den skal gå gjennom det gitte punktet, som vi kaller p, q. "
            f"{mark('sub')}Da setter du inn x lik p og y lik q, og får: q er lik f derivert av t ganger p minus t, "
            f"pluss f av t. {mark('one')}Nå er t den eneste ukjente, så du løser likningen for t. "
            f"{mark('each')}Hver løsning gir et tangeringspunkt, og dermed én tangent."
        ):
            self.play(Write(old), FadeIn(old_note), run_time=1.5)
            self.wait_until_bookmark("t")
            self.play(FadeIn(names[0], shift=DOWN * 0.15))
            self.wait_until_bookmark("tan")
            self.play(ReplacementTransform(old, tan), ReplacementTransform(old_note, tan_note), run_time=1.5)
            self.wait_until_bookmark("pq")
            self.play(FadeIn(names[1], shift=DOWN * 0.15))
            self.wait_until_bookmark("sub")
            self.play(GrowArrow(arrow), FadeIn(sub))
            self.play(ReplacementTransform(tan.copy(), rule), run_time=1.5)
            self.wait_until_bookmark("one")
            self.play(Create(box), *(Indicate(rule[i], color=ACCENT) for i in (2, 5, 7)))
            self.wait_until_bookmark("each")
            self.play(FadeIn(solve, shift=UP * 0.15))
        self.clear()

    # --- 2 · eksempel -------------------------------------------------------------------------

    def example(self):
        self.section(2)
        axes, graph, p, f_label = parabola_axes()
        pl = p_label(p)
        g_dot = Dot(axes.c2p(2, 4), radius=0.1, color=MUTED)
        g_label = MathTex(r"(t,\ t^2)", font_size=32, color=MUTED).next_to(g_dot, LEFT, 0.15)
        g_line = DashedLine(axes.c2p(1.25, 1), axes.c2p(3.5, 10), color=MUTED, dash_length=0.1)  # y = 4x − 4, above «1»

        caps = [Text(t, font_size=24, color=MUTED) for t in ("1  Tangeringspunktet", "2  Tangenten i t",
                                                               "3  Sett inn P(1, −3)")]
        lines = [
            MathTex(r"f'(x) = 2x \qquad (t,\ t^2),\ \ f'(t) = 2t", font_size=38),
            MathTex(r"y = 2t(x - t) + t^2", font_size=38),
            MathTex(r"-3 = 2t(1 - t) + t^2 = 2t - t^2", font_size=38),
            MathTex(r"t^2 - 2t - 3 = 0", font_size=38),
            MathTex(r"(t - 3)(t + 1) = 0", font_size=38),
            MathTex(r"t = 3 \quad \text{eller} \quad t = -1", font_size=42, color=ACCENT),
        ]
        self.panel(caps[0], lines[0], caps[1], lines[1], caps[2], *lines[2:], gaps=(2, 4))
        answer_box = SurroundingRectangle(lines[5], color=ACCENT, buff=0.12, corner_radius=0.06)
        touch = VGroup(*(Dot(axes.c2p(t, t * t), radius=0.1, color=ACCENT) for t in (-1, 3)))
        with self.voiceover(
            "La oss regne eksempelet. f av x er x i andre, og punktet er P, én, minus tre. "
            f"{mark('s1')}Steg én: tangeringspunktet. Den deriverte er to x. I punktet t, t i andre, er "
            f"stigningstallet derfor to t. {mark('s2')}Steg to: tangenten i t. Sett inn i formelen: y er lik "
            f"to t ganger x minus t, pluss t i andre. {mark('s3')}Steg tre: sett inn P. x er én og y er minus tre, "
            f"så minus tre er lik to t ganger én minus t, pluss t i andre. Ganger du ut, får du to t minus t i andre. "
            f"{mark('quad')}Flytt alt over på én side: t i andre minus to t minus tre er lik null. "
            f"{mark('fac')}Det er en andregradslikning. Faktoriser, eller bruk a-b-c-formelen. "
            f"{mark('sol')}Du får t lik tre eller t lik minus én."
        ):
            self.play(Create(axes), Create(graph), FadeIn(f_label), GrowFromCenter(p), FadeIn(pl), run_time=1.2)
            self.wait_until_bookmark("s1")
            self.play(FadeIn(caps[0]), Write(lines[0]), GrowFromCenter(g_dot), FadeIn(g_label))
            self.wait_until_bookmark("s2")
            self.play(FadeIn(caps[1]), Write(lines[1]), Create(g_line))
            self.wait_until_bookmark("s3")
            self.play(FadeIn(caps[2]), Write(lines[2]), Flash(p, color=ACCENT, line_length=0.25), run_time=1.5)
            self.wait_until_bookmark("quad")
            self.play(Write(lines[3]))
            self.wait_until_bookmark("fac")
            self.play(Write(lines[4]))
            self.wait_until_bookmark("sol")
            self.play(Write(lines[5]), Create(answer_box), FadeOut(VGroup(g_dot, g_label, g_line)),
                      FadeIn(touch))
        self.wait(0.5)
        self.clear()

        self.heading(2)
        axes, graph, p, f_label = parabola_axes()
        pl = p_label(p)
        lines_on = VGroup(tangent(axes, 3), tangent(axes, -1))
        touch = VGroup(*(Dot(axes.c2p(t, t * t), radius=0.1, color=ACCENT) for t in (3, -1)))
        rows = [
            MathTex(r"t = 3:\quad f(3) = 9,\ \ f'(3) = 6", font_size=38),
            MathTex(r"y = 6(x - 3) + 9 = 6x - 9", font_size=40, color=ACCENT),
            MathTex(r"t = -1:\quad f(-1) = 1,\ \ f'(-1) = -2", font_size=38),
            MathTex(r"y = -2(x + 1) + 1 = -2x - 1", font_size=40, color=ACCENT),
            Text("Kontroll: begge går gjennom P", font_size=26, color=GREEN),
            MathTex(r"6 \cdot 1 - 9 = -3 \qquad -2 \cdot 1 - 1 = -3", font_size=38, color=GREEN),
        ]
        self.panel(*rows, gaps=(2, 4, 4))
        with self.voiceover(
            "Hver løsning gir en tangent. "
            f"{mark('t3')}Med t lik tre er tangeringspunktet tre, ni, og stigningstallet er seks. "
            f"{mark('y3')}Formelen gir y lik seks ganger x minus tre, pluss ni, altså y lik seks x minus ni. "
            f"{mark('t1')}Med t lik minus én er punktet minus én, én, og stigningstallet minus to. "
            f"{mark('y1')}Det gir y lik minus to x minus én. "
            f"{mark('c')}Kontroller at begge går gjennom P. Seks ganger én minus ni er minus tre, og minus to "
            "ganger én minus én er også minus tre. Begge stemmer."
        ):
            self.play(Create(axes), Create(graph), FadeIn(f_label), GrowFromCenter(p), FadeIn(pl), run_time=1.2)
            self.wait_until_bookmark("t3")
            self.play(Write(rows[0]), GrowFromCenter(touch[0]))
            self.wait_until_bookmark("y3")
            self.play(Write(rows[1]), Create(lines_on[0]))
            self.wait_until_bookmark("t1")
            self.play(Write(rows[2]), GrowFromCenter(touch[1]))
            self.wait_until_bookmark("y1")
            self.play(Write(rows[3]), Create(lines_on[1]))
            self.wait_until_bookmark("c")
            self.play(FadeIn(rows[4]), Write(rows[5]), Flash(p, color=GREEN, line_length=0.25))
        self.wait(0.5)
        self.clear()

    # --- 3 · vanlige feil ---------------------------------------------------------------------

    def mistakes(self):
        self.section(3)
        axes, graph, p, f_label = parabola_axes()
        pl = p_label(p, DOWN * 0.1)  # off the red line, which leaves P up to the right
        axes.x_axis.numbers.remove(axes.x_axis.numbers[3])  # «2»: the red line y = 2x − 5 runs through it
        bad = line_in(axes, 2, -5, RED)
        on = Dot(axes.c2p(1, 1), radius=0.09, color=MUTED)
        real = DashedLine(axes.c2p(0, -1), axes.c2p(4, 7), color=MUTED, dash_length=0.1)  # y = 2x − 1, clear of «−2»
        rows = [
            Text("Feil: P brukt som tangeringspunkt", font_size=28, color=RED),
            MathTex(r"f'(1) = 2", font_size=42, color=RED),
            MathTex(r"y + 3 = 2(x - 1)", font_size=42, color=RED),
            MathTex(r"y = 2x - 5", font_size=42, color=RED),
            Text("berører ikke grafen", font_size=26, color=RED),
            Text("Sjekk først om punktet ligger på grafen:", font_size=26, color=GREEN),
            MathTex(r"f(1) = 1 \neq -3", font_size=42, color=GREEN),
        ]
        self.panel(*rows, gaps=(1, 5, 5))
        with self.voiceover(
            "Den vanligste feilen er å bruke P som tangeringspunkt. "
            f"{mark('w')}Da regner du ut f derivert av én, som er to, {mark('w2')}og lager linja gjennom P med "
            f"stigningstall to. Det gir y lik to x minus fem. {mark('miss')}Men se på grafen: linja berører ikke "
            f"grafen i det hele tatt. {mark('why')}f derivert av én er stigningstallet i punktet én, én, på grafen, "
            f"ikke i P. {mark('tip')}Sjekk derfor først om punktet ligger på grafen. f av én er én, ikke minus tre. "
            "Ligger punktet utenfor grafen, må du bruke t."
        ):
            self.play(Create(axes), Create(graph), FadeIn(f_label), GrowFromCenter(p), FadeIn(pl),
                      FadeIn(rows[0]), run_time=1.2)
            self.wait_until_bookmark("w")
            self.play(Write(rows[1]))
            self.wait_until_bookmark("w2")
            self.play(Write(rows[2]))
            self.play(Write(rows[3]))
            self.wait_until_bookmark("miss")
            self.play(Create(bad), FadeIn(rows[4]), run_time=1.5)
            self.wait_until_bookmark("why")
            self.play(GrowFromCenter(on), Create(real))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(rows[5]), Write(rows[6]))
        self.clear()

        self.heading(3)
        axes, graph, p, f_label = parabola_axes()
        pl = p_label(p)
        first = VGroup(tangent(axes, 3), Dot(axes.c2p(3, 9), radius=0.1, color=ACCENT))
        second = VGroup(tangent(axes, -1, GREEN), Dot(axes.c2p(-1, 1), radius=0.1, color=GREEN))
        q = Dot(axes.c2p(0, 1), radius=0.1, color=MUTED)
        ql = MathTex("Q", font_size=32, color=MUTED).next_to(q, UR, 0.08)
        rows = [
            Text("Feil: bare én tangent", font_size=28, color=RED),
            MathTex(r"t^2 - 2t - 3 = 0", font_size=42),
            MathTex(r"t = 3 \;\Rightarrow\; y = 6x - 9", font_size=42, color=ACCENT),
            MathTex(r"t = -1 \;\Rightarrow\; y = -2x - 1", font_size=42, color=GREEN),
            Text("Hver løsning t gir én tangent", font_size=26, color=GREEN),
            MathTex(r"Q(0,\ 1):\ \ 1 = 2t(0 - t) + t^2 = -t^2", font_size=38, color=MUTED),
            Text("ingen løsning, ingen tangent", font_size=26, color=MUTED),
        ]
        self.panel(*rows, gaps=(1, 5, 5))
        stop = Text("og stoppe her", font_size=24, color=RED).next_to(rows[2], RIGHT, 0.3)
        with self.voiceover(
            f"Den andre feilen er å stoppe etter den første løsningen. {mark('w')}Andregradslikningen ga t lik tre "
            f"og t lik minus én. {mark('one')}Tar du bare med t lik tre, finner du bare den ene tangenten, og mister "
            f"poeng. {mark('ok')}Hver løsning for t gir sin egen tangent, så her er det to. "
            f"{mark('count')}Antall løsninger forteller hvor mange tangenter det finnes. "
            f"{mark('q')}Ligger punktet over parabelen, for eksempel i Q, null, én, får du minus t i andre er lik én. "
            f"{mark('none')}Den likningen har ingen løsning, og da finnes det ingen tangent gjennom punktet."
        ):
            self.play(Create(axes), Create(graph), FadeIn(f_label), GrowFromCenter(p), FadeIn(pl),
                      FadeIn(rows[0]), run_time=1.2)
            self.wait_until_bookmark("w")
            self.play(Write(rows[1]))
            self.wait_until_bookmark("one")
            self.play(Write(rows[2]), Create(first[0]), GrowFromCenter(first[1]))
            self.play(FadeIn(stop))
            self.wait_until_bookmark("ok")
            self.play(FadeOut(stop), Write(rows[3]), Create(second[0]), GrowFromCenter(second[1]))
            self.wait_until_bookmark("count")
            self.play(FadeIn(rows[4]))
            self.wait_until_bookmark("q")
            self.play(GrowFromCenter(q), FadeIn(ql), Write(rows[5]))
            self.wait_until_bookmark("none")
            self.play(FadeIn(rows[6]))
        self.clear()

    # --- 4 · eksamensoppgave ------------------------------------------------------------------

    def exam_task(self):
        self.section(4)
        source = VGroup(
            Text("Eksamen R1 vår 2026 · Del 2 · Oppgave 5", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        # Word for word from the task (bokmål, PDF page 21).
        task = VGroup(
            MarkupText("En funksjon <i>f</i> er gitt ved", font_size=32),
            MathTex(r"f(x) = e^{2x} \quad \text{der } x \in \mathbb{R}.", font_size=48),
            MarkupText("Grafen til <i>f</i> har én tangent som går gjennom origo.", font_size=32),
            MarkupText("Bestem eksakte verdier for koordinatene til tangeringspunktet.", font_size=32),
        ).arrange(DOWN, buff=0.4)
        fit(task, config.frame_width - 2.4)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.6)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra R1 våren 2026, del 2. "
            f"{mark('task')}En funksjon f er gitt ved f av x lik e opphøyd i to x. {mark('one')}Grafen til f har én "
            f"tangent som går gjennom origo. {mark('q')}Bestem eksakte verdier for koordinatene til "
            "tangeringspunktet. Origo ligger ikke på grafen, så dette er akkurat metoden vi har sett på. "
            "Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task[:2]), run_time=1.5)
            self.wait_until_bookmark("one")
            self.play(Write(task[2]), run_time=1.2)
            self.wait_until_bookmark("q")
            self.play(Write(task[3]), run_time=1.2)
        self.wait(1)
        self.clear()

        self.heading(4)
        axes = Axes(
            x_range=[-1.5, 1.5, 0.5], y_range=[-2, 8, 2], x_length=5.6, y_length=5.4,
            axis_config={"color": AXIS, "tip_width": 0.18, "tip_height": 0.18},
            x_axis_config={"decimal_number_config": {"num_decimal_places": 0}},  # «1», not «1.0»
        ).shift(LEFT * 3.5 + DOWN * 0.45)
        axes.x_axis.add_numbers([-1, 1], font_size=22)
        axes.y_axis.add_numbers([2, 4, 6], font_size=22)
        # e^(2x) leaves the top of the axes (y = 8) at x = ln(8)/2 ≈ 1,04.
        graph = axes.plot(lambda x: np.exp(2 * x), x_range=[-1.5, 1.0397, 0.01], color=FG, stroke_width=5)
        f_label = MathTex(r"f(x) = e^{2x}", font_size=36).next_to(axes.c2p(-1.5, 7), RIGHT, 0.3)
        origo = Dot(axes.c2p(0, 0), radius=0.1, color=FG).set_z_index(2)
        o_label = MathTex(r"(0,\ 0)", font_size=30).next_to(origo, DR, 0.1)
        e = float(np.e)
        g_dot = Dot(axes.c2p(0.25, e**0.5), radius=0.09, color=MUTED)
        g_label = MathTex(r"(t,\ e^{2t})", font_size=30, color=MUTED).next_to(g_dot, RIGHT, 0.2)
        touch = Dot(axes.c2p(0.5, e), radius=0.11, color=ACCENT).set_z_index(2)
        t_label = MathTex(r"\left(\tfrac{1}{2},\ e\right)", font_size=34, color=ACCENT).next_to(touch, RIGHT, 0.25)
        t_label.add_background_rectangle(color=BG, opacity=0.85, buff=0.05)
        line = line_in(axes, 2 * e, 0)

        caps = [Text(t, font_size=24, color=MUTED) for t in ("1  Tangeringspunktet", "2  Tangenten i t",
                                                               "3  Gjennom origo: x = 0 og y = 0")]
        lines = [
            MathTex(r"f'(x) = 2e^{2x}", font_size=40),
            MathTex(r"(t,\ e^{2t}),\ \ f'(t) = 2e^{2t}", font_size=40),
            MathTex(r"y = 2e^{2t}(x - t) + e^{2t}", font_size=40),
            MathTex(r"0 = 2e^{2t}(0 - t) + e^{2t}", font_size=40),
            MathTex(r"0 = e^{2t}(1 - 2t)", font_size=40),
        ]
        panel = self.panel(caps[0], *lines[:2], caps[1], lines[2], caps[2], *lines[3:], gaps=(3, 5))
        with self.voiceover(
            "Vi bruker de samme stegene, med origo, null, null, som det gitte punktet. "
            f"{mark('s1')}Med kjerneregelen er den deriverte to e opphøyd i to x. {mark('pt')}Tangeringspunktet "
            f"kaller vi t, e opphøyd i to t, og stigningstallet der er to e opphøyd i to t. "
            f"{mark('s2')}Tangenten i t er y lik to e opphøyd i to t, ganger x minus t, pluss e opphøyd i to t. "
            f"{mark('s3')}Den skal gå gjennom origo, så sett inn x lik null og y lik null. Pass på at det er x og y "
            f"som blir null, ikke t. {mark('fac')}Faktoriser ut e opphøyd i to t. Da står det: null er lik "
            "e opphøyd i to t, ganger én minus to t."
        ):
            self.play(Create(axes), Create(graph), FadeIn(f_label), GrowFromCenter(origo), FadeIn(o_label),
                      run_time=1.2)
            self.wait_until_bookmark("s1")
            self.play(FadeIn(caps[0]), Write(lines[0]))
            self.wait_until_bookmark("pt")
            self.play(Write(lines[1]), GrowFromCenter(g_dot), FadeIn(g_label))
            self.wait_until_bookmark("s2")
            self.play(FadeIn(caps[1]), Write(lines[2]), run_time=1.5)
            self.wait_until_bookmark("s3")
            self.play(FadeIn(caps[2]), Write(lines[3]), Flash(origo, color=ACCENT, line_length=0.25), run_time=1.5)
            self.wait_until_bookmark("fac")
            self.play(Write(lines[4]))
        self.wait(0.5)

        rows = [
            MathTex(r"0 = e^{2t}(1 - 2t)", font_size=40),
            MathTex(r"e^{2t} > 0 \;\Rightarrow\; 1 - 2t = 0 \;\Rightarrow\; t = \tfrac{1}{2}", font_size=40),
            Text("én løsning, altså én tangent", font_size=24, color=MUTED),
            MathTex(r"f\left(\tfrac{1}{2}\right) = e^{2 \cdot \frac{1}{2}} = e", font_size=40),
            Text("Tangeringspunktet:", font_size=26, color=MUTED),
            MathTex(r"\left(\tfrac{1}{2},\ e\right)", font_size=56, color=ACCENT),
            Text("Kontroll:", font_size=26, color=GREEN),
            MathTex(r"y = 2e\left(x - \tfrac{1}{2}\right) + e = 2ex", font_size=40, color=GREEN),
        ]
        self.panel(*rows, gaps=(1, 3, 4, 6))
        answer_box = SurroundingRectangle(rows[5], color=ACCENT, buff=0.15, corner_radius=0.08)
        with self.voiceover(
            f"{mark('pos')}e opphøyd i to t er alltid positiv, og blir aldri null. Derfor må én minus to t være null, "
            f"{mark('half')}og t er en halv. Det er bare én løsning, altså én tangent, akkurat som oppgaven sier. "
            f"{mark('y')}Andrekoordinaten er f av en halv, e opphøyd i to ganger en halv, som er e. "
            f"{mark('ans')}Tangeringspunktet er en halv, e. "
            f"{mark('chk')}Kontroll: tangenten blir y lik to e ganger x minus en halv, pluss e, altså y lik to e x. "
            "Den går gjennom origo, så svaret stemmer."
        ):
            self.play(FadeOut(VGroup(*panel[:-1])), ReplacementTransform(panel[-1], rows[0]))
            self.wait_until_bookmark("pos")
            self.play(Write(rows[1]), run_time=1.5)
            self.wait_until_bookmark("half")
            self.play(FadeIn(rows[2]))
            self.wait_until_bookmark("y")
            self.play(Write(rows[3]), FadeOut(VGroup(g_dot, g_label)), GrowFromCenter(touch))
            self.wait_until_bookmark("ans")
            self.play(FadeIn(rows[4]), Write(rows[5]), Create(answer_box), FadeIn(t_label))
            self.wait_until_bookmark("chk")
            self.play(FadeIn(rows[6]), Write(rows[7]), Create(line), run_time=1.5)
            self.play(Flash(origo, color=GREEN, line_length=0.25))
        self.clear()

    # --- 5 · oppsummering ---------------------------------------------------------------------

    def summary(self):
        self.section(5)
        rule = MathTex(*RULE, font_size=64).shift(UP * 1.5)
        for part in (rule[0], rule[4]):
            part.set_color(ACCENT)
        box = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Kall tangeringspunktet (t, f(t))", font_size=28),
            Text("2. Skriv tangenten i t", font_size=28),
            Text("3. Sett inn det gitte punktet: x = p og y = q", font_size=28),
            Text("4. Løs for t: hver løsning gir én tangent", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.55)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        fit(more, config.frame_width - 1)
        with self.voiceover(
            "Kort oppsummert: ligger punktet utenfor grafen, vet du ikke hvor tangenten berører grafen. "
            f"{mark('r1')}Kall derfor tangeringspunktet t, f av t. {mark('r2')}Skriv tangenten i t med formelen. "
            f"{mark('r3')}Sett inn det gitte punktet for x og y, {mark('r4')}og løs likningen for t. Hver løsning "
            f"gir én tangent, så se etter flere. {mark('more')}Vil du øve mer, finner du oppgaver med hint og "
            "løsningsforslag på Enkel Lærings pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(rule))
            for i, r in enumerate(recap, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)

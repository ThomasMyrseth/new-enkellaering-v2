"""Kontinuerlig i a · Matematikk R1 · Grenseverdier og kontinuitet · Kontinuitet og deriverbarhet.

Content: server/knowledge_base/r1/grenseverdier-og-kontinuitet/kontinuitet-og-deriverbarhet.md, rule
«Kontinuerlig i a», with the topic's key point «Hver del av en delt forskrift er som regel kontinuerlig.
Sjekk bare skjøtepunktene». «Deriverbar i a» has its own video; this one names it once, in the summary.
Exam task: Eksamen R1 vår 2025 (REA3056, LK20), del 1, oppgave 5a, Utdanningsdirektoratet, PDF page 12
(bokmål). The video shows only a); b) asks about «deriverbar» and belongs to that rule's video.
The solutions are our own. Every number on screen was checked with sympy, with limits taken piece by piece
(sympy's limit() of a Piecewise gave 5 from the left for the k = 6 function, so it is not trusted here) and
confirmed by f(a ± 10⁻⁹): f(x) = x + 2 for x < 1 and k − x for x ≥ 1 has left limit 1 + 2 = 3, right limit
k − 1 and f(1) = k − 1, and k − 1 = 3 gives k = 4; k = 6 gives 3, 5, 5 (a jump) and k = 4 gives 3, 3, 3;
g(x) = x + 2 for x < 1, 5 for x = 1, 4 − x for x > 1 gives 3, 3 and g(1) = 5; the exam's f(x) = x² + 2 for
x < 0 and 2eˣ for x ≥ 0 gives 0² + 2 = 2 from the left, 2e⁰ = 2 · 1 = 2 from the right and f(0) = 2;
the graphs: x + 2 crosses the y-axis at 2, 6 − x and 4 − x are 2,2 and 0,2 at x = 3,8, x² + 2 = 6 at
x = −2 and 2eˣ = 6 at x = ln 3 ≈ 1,10.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

S=scenes/r1/kontinuitet-og-deriverbarhet/kontinuerlig_i.py
Draft (silent, free):  DRAFT=1 ELEVEN_API_KEY=invalid-on-purpose ./render.sh $S KontinuerligI preview
With voice:            ./render.sh $S KontinuerligI
Final:                 ./render.sh $S KontinuerligI final
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, BG, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

# The rule as the KB writes it.
RULE = r"\lim_{x \to a^-} f(x) = \lim_{x \to a^+} f(x) = f(a)"
TITLE = "Når er en funksjon kontinuerlig? | R1 matematikk"  # the rule label «Kontinuerlig i $a$» reads wrong
TOPIC_URL = "enkellaering.no/pensum/r1/grenseverdier-og-kontinuitet/kontinuitet-og-deriverbarhet"
AGENDA = [
    "Hva betyr kontinuerlig?",
    "Et eksempel: finn k",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]
K_CASES = r"f(x) = \begin{cases} x + 2, & x < 1 \\ %s - x, & x \geq 1 \end{cases}"


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def closed(point: np.ndarray) -> Dot:
    """The end of a piece that includes its end point."""
    return Dot(point, radius=0.1, color=FG).set_z_index(3)


def hole(point: np.ndarray) -> Circle:
    """The end of a piece that stops just before its end point: a white dot with a ring."""
    return Circle(radius=0.1, color=FG, stroke_width=4, fill_color=BG, fill_opacity=1).move_to(point).set_z_index(2)


# --- the example f(x) = x + 2 for x < 1 and k − x for x ≥ 1, continuous for k = 4 ---------------------


def k_axes(x_length: float = 5.6, y_length: float = 4.4) -> Axes:
    axes = Axes(
        x_range=[-1, 4, 1], y_range=[0, 6, 1], x_length=x_length, y_length=y_length,
        axis_config={"color": AXIS, "font_size": 24},
    )
    axes.x_axis.add_numbers([1, 2, 3], font_size=24)
    axes.y_axis.add_numbers([1, 3, 5], font_size=24)  # not 2: x + 2 crosses the y-axis there
    return axes


def left_piece(axes: Axes) -> VGroup:
    """x + 2 for x < 1, ending in a hole at (1, 3)."""
    return VGroup(axes.plot(lambda x: x + 2, x_range=[-1, 1], color=FG, stroke_width=5), hole(axes.c2p(1, 3)))


def right_piece(axes: Axes, k: float) -> VGroup:
    """k − x for x ≥ 1, starting in a filled dot at (1, k − 1)."""
    line = axes.plot(lambda x: k - x, x_range=[1, 3.8], color=FG, stroke_width=5)
    return VGroup(line, closed(axes.c2p(1, k - 1)))


def approach(axes: Axes, fn, start: float, end: float) -> tuple[Dot, VMobject]:
    """A dot that slides along the graph of fn from x = start to x = end, and its (invisible) path."""
    path = axes.plot(fn, x_range=sorted([start, end]))
    if start > end:
        path.reverse_points()
    return Dot(path.get_start(), radius=0.12, color=ACCENT).set_z_index(4), path


def level(axes: Axes, x0: float, y0: float) -> DashedLine:
    """A dashed line from the point (x0, y0) to the y-axis, to read off the value."""
    return DashedLine(axes.c2p(x0, y0), axes.c2p(0, y0), color=ACCENT, dash_length=0.1, stroke_width=3)


class KontinuerligI(VoiceoverScene):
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

    def rule_card(self, font_size: float, width: float) -> VGroup:
        rule = fit(MathTex(RULE, font_size=font_size), width)
        card = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.12, fill_color=FILL, fill_opacity=0.35)
        return VGroup(card, rule)

    def slide(self, axes: Axes, fn, start: float, end: float, run_time: float = 1.8) -> Dot:
        dot, path = approach(axes, fn, start, end)
        self.play(FadeIn(dot, scale=0.5), run_time=0.3)
        self.play(MoveAlongPath(dot, path), run_time=run_time, rate_func=smooth)
        return dot

    # --- intro: a graph that jumps, then joins as k changes; then the agenda ----------------------

    def intro(self):
        axes = k_axes().move_to(LEFT * 3.5 + DOWN * 1.1)
        k = ValueTracker(6)
        left = left_piece(axes)
        right = always_redraw(lambda: right_piece(axes, k.get_value()))
        cases = MathTex(K_CASES % "k", font_size=38).next_to(axes, UP, 0.3).align_to(axes, LEFT)
        k_label = always_redraw(
            lambda: MathTex(f"k = {round(k.get_value())}", font_size=40, color=ACCENT).next_to(cases, RIGHT, 0.7)
        )
        gap = Line(axes.c2p(1, 3.15), axes.c2p(1, 4.85), color=RED, stroke_width=5)

        title = VGroup(Text("Kontinuerlig i", font_size=72, weight=BOLD), MathTex("a", font_size=96))
        title.arrange(RIGHT, buff=0.3)
        title[1].align_to(title[0][-1], DOWN)  # on the baseline of «i», not under the g's descender
        fit(title, 6.2)
        sub = Text("Matematikk R1 · Grenseverdier og kontinuitet", font_size=24, color=MUTED)
        card = self.rule_card(40, 5.8)
        right_col = VGroup(title, sub, card).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.5 + UP * 0.3)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(axes, left, right, cases, k_label, right_col, brand)

        with self.voiceover(
            "Her er en funksjon med delt forskrift. Til venstre for én følger grafen x pluss to, og til høyre "
            f"følger den k minus x. {mark('jump')}Med k lik seks hopper grafen i x lik én. Skal du tegne den, må "
            f"du løfte blyanten. {mark('slide')}Endrer vi k, flytter den høyre delen seg. {mark('join')}Med k lik "
            f"fire møtes de to delene, og grafen henger sammen. {mark('rule')}Da sier vi at f er kontinuerlig i én. "
            "I denne videoen lærer du å sjekke det med regning, ved hjelp av grenseverdier."
        ):
            self.wait_until_bookmark("jump")
            self.play(Create(gap), run_time=0.8)
            self.play(*(Flash(axes.c2p(1, y), color=RED, flash_radius=0.3) for y in (3, 5)))
            self.wait_until_bookmark("slide")
            self.play(FadeOut(gap), k.animate.set_value(5), run_time=1.5)
            self.wait_until_bookmark("join")
            self.play(k.animate.set_value(4), run_time=1.5)
            self.play(Flash(axes.c2p(1, 3), color=ACCENT, flash_radius=0.35))
            self.wait_until_bookmark("rule")
            self.play(Circumscribe(card, color=ACCENT, fade_out=True), run_time=1.5)
        for m in (right, k_label):
            m.clear_updaters()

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
            f"I denne videoen ser vi først {mark('r1')}hva kontinuerlig betyr, med grenseverdier fra hver side. "
            f"{mark('r2')}Så regner vi ut k i funksjonen du nettopp så. {mark('r3')}Vi tar de to vanligste "
            f"feilene, {mark('r4')}løser en ekte eksamensoppgave {mark('r5')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(axes, left, right, cases, k_label, brand)),
                right_col.animate.move_to(LEFT * 3.5),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva betyr kontinuerlig ------------------------------------------------------------

    def the_rule(self):
        self.section(1)
        axes = k_axes().move_to(LEFT * 3.6 + DOWN * 1.1)
        left, right = left_piece(axes), right_piece(axes, 6)
        cases = MathTex(K_CASES % "6", font_size=38).next_to(axes, UP, 0.3).align_to(axes, LEFT)
        lv, rv = level(axes, 1, 3), level(axes, 1, 5)

        lim_l = MathTex(r"\lim_{x \to 1^-} f(x) = 3", font_size=48)
        note_l = Text("x går mot 1 fra venstre", font_size=26, color=MUTED)
        lim_r = MathTex(r"\lim_{x \to 1^+} f(x) = 5", font_size=48)
        note_r = Text("x går mot 1 fra høyre", font_size=26, color=MUTED)
        verdict = VGroup(MathTex(r"3 \neq 5", font_size=48), Text("grafen hopper", font_size=32, color=ACCENT))
        verdict.arrange(RIGHT, buff=0.4)
        col = VGroup(
            VGroup(lim_l, note_l).arrange(DOWN, aligned_edge=LEFT, buff=0.15),
            VGroup(lim_r, note_r).arrange(DOWN, aligned_edge=LEFT, buff=0.15),
            verdict,
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(RIGHT * 3.4 + DOWN * 0.2)

        with self.voiceover(
            "Henger grafen sammen? For å svare ser vi på hva f av x nærmer seg når x kommer nær skjøtepunktet. "
            f"{mark('left')}Kommer vi fra venstre, følger vi x pluss to. Når x går mot én, går f av x mot tre. "
            f"{mark('lnot')}Det skriver vi slik: grenseverdien når x går mot én fra venstre, er tre. Det lille "
            f"minustegnet betyr fra venstre. {mark('right')}Kommer vi fra høyre, følger vi seks minus x. Den går "
            f"mot fem. {mark('rnot')}Her betyr plusstegnet fra høyre. {mark('diff')}Tre og fem er ikke like. De to "
            "delene møtes ikke, og grafen hopper."
        ):
            self.play(Create(axes), Create(left[0]), Create(right[0]), FadeIn(cases), run_time=1.5)
            self.play(FadeIn(left[1]), FadeIn(right[1]))
            self.wait_until_bookmark("left")
            ldot = self.slide(axes, lambda x: x + 2, -0.7, 0.96)
            self.play(Create(lv))
            self.wait_until_bookmark("lnot")
            self.play(Write(lim_l), FadeIn(note_l, shift=UP * 0.1), run_time=1.5)
            self.wait_until_bookmark("right")
            rdot = self.slide(axes, lambda x: 6 - x, 3.6, 1.04)
            self.play(Create(rv))
            self.wait_until_bookmark("rnot")
            self.play(Write(lim_r), FadeIn(note_r, shift=UP * 0.1), run_time=1.5)
            self.wait_until_bookmark("diff")
            self.play(FadeIn(verdict, shift=UP * 0.15), Indicate(VGroup(ldot, rdot), color=RED))
        self.wait(0.5)
        self.clear()

        self.heading(1)
        rule = MathTex(r"\lim_{x \to a^-} f(x)", "=", r"\lim_{x \to a^+} f(x)", "=", "f(a)", font_size=64)
        rule.move_to(UP * 1.75)
        braces = VGroup()
        for part, text in ((rule[0], "fra venstre"), (rule[2], "fra høyre"), (rule[4], "verdien i a")):
            brace = Brace(part, DOWN, color=ACCENT, buff=0.12)
            braces.add(VGroup(brace, Text(text, font_size=26, color=ACCENT).next_to(brace, DOWN, 0.1)))
        conds = VGroup(
            MathTex(r"1.\ \ f(a) \text{ er definert}", font_size=42),
            MathTex(r"2.\ \ \text{grenseverdien fra venstre} = \text{grenseverdien fra høyre}", font_size=42),
            MathTex(r"3.\ \ \text{begge er lik } f(a)", font_size=42),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(braces, DOWN, 0.6).set_x(0)
        brudd = MathTex(
            r"f \text{ definert i } a\text{, men ikke kontinuerlig:}\ \ a \text{ er et bruddpunkt}",
            font_size=36, color=MUTED,
        ).next_to(conds, DOWN, 0.55)
        with self.voiceover(
            f"Nå kan vi skrive regelen. f er kontinuerlig i et punkt a når {mark('l')}grenseverdien fra venstre, "
            f"{mark('r')}grenseverdien fra høyre {mark('fa')}og funksjonsverdien f av a er like. {mark('c1')}Tre "
            f"ting må altså stemme: f av a må være definert, {mark('c2')}grenseverdiene fra venstre og fra høyre "
            f"må være like, {mark('c3')}og de må være lik f av a. Da kan du tegne grafen gjennom punktet uten å "
            f"løfte blyanten. {mark('brudd')}Er f definert i a, men ikke kontinuerlig der, kaller vi a et "
            "bruddpunkt."
        ):
            self.play(Write(rule), run_time=1.5)
            for key, i, brace in (("l", 0, braces[0]), ("r", 2, braces[1]), ("fa", 4, braces[2])):
                self.wait_until_bookmark(key)
                self.play(rule[i].animate.set_color(ACCENT), FadeIn(brace, shift=UP * 0.1), run_time=0.8)
            for key, c in zip(("c1", "c2", "c3"), conds):
                self.wait_until_bookmark(key)
                self.play(FadeIn(c, shift=RIGHT * 0.2), run_time=0.6)
            self.wait_until_bookmark("brudd")
            self.play(FadeIn(brudd, shift=UP * 0.1))
        self.wait(0.5)
        self.clear()

    # --- 2 · eksempel: finn k ----------------------------------------------------------------------

    def example(self):
        self.section(2)
        task = VGroup(
            MathTex(K_CASES % "k", font_size=42),
            MathTex(r"\text{Bestem } k \text{ slik at } f \text{ blir kontinuerlig i } x = 1.", font_size=38),
        ).arrange(RIGHT, buff=0.8).to_edge(UP, buff=1.2)
        fit(task, config.frame_width - 1.2)
        steps = VGroup(
            MathTex(r"\lim_{x \to 1^-} f(x) = 1 + 2 = 3", font_size=44),
            MathTex(r"\lim_{x \to 1^+} f(x) = k - 1", font_size=44),
            MathTex(r"f(1) = k - 1", font_size=44),
            MathTex(r"k - 1 = 3 \;\Rightarrow\; k = 4", font_size=48),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).next_to(task, DOWN, 0.6).to_edge(LEFT, buff=1.2)
        notes = VGroup(
            MathTex(r"\text{venstre del: } x + 2", font_size=34, color=MUTED),
            MathTex(r"\text{høyre del: } k - x", font_size=34, color=MUTED),
            MathTex(r"\text{likhetstegnet står i } x \geq 1", font_size=34, color=MUTED),
        )
        for note, step in zip(notes, steps):
            note.move_to(step).set_x(2.0, LEFT)
        answer_box = SurroundingRectangle(steps[3], color=ACCENT, buff=0.2, corner_radius=0.08)
        with self.voiceover(
            f"Nå regner vi ut k i funksjonen fra starten. {mark('task')}Bestem k slik at f blir kontinuerlig i x "
            f"lik én. {mark('parts')}Hver del er en rett linje, og den henger sammen av seg selv. Grafen kan bare "
            "hoppe der forskriften skifter, i skjøtepunktet x lik én. Så det er bare der du trenger å sjekke."
        ):
            self.wait_until_bookmark("task")
            self.play(Write(task), run_time=2)
            self.wait_until_bookmark("parts")
            self.play(Indicate(task[0], color=ACCENT, scale_factor=1.05), run_time=1.2)
        with self.voiceover(
            f"{mark('left')}Fra venstre bruker vi den venstre delen, x pluss to. Sett inn én: én pluss to er tre. "
            f"{mark('right')}Fra høyre bruker vi k minus x. Den går mot k minus én. {mark('fa')}Og f av én? "
            "Likhetstegnet står i den høyre delen, x større enn eller lik én. Så f av én er også k minus én."
        ):
            for key, step, note in zip(("left", "right", "fa"), steps, notes):
                self.wait_until_bookmark(key)
                self.play(Write(step), FadeIn(note, shift=LEFT * 0.2), run_time=1.4)
        with self.voiceover(
            f"{mark('eq')}For at grafen skal henge sammen, må alle tre være like. k minus én må altså være tre, "
            f"{mark('k')}og det gir k lik fire."
        ):
            self.wait_until_bookmark("eq")
            self.play(Write(steps[3][0][:5]), run_time=1)  # k − 1 = 3
            self.wait_until_bookmark("k")
            self.play(Write(steps[3][0][5:]), Create(answer_box))
        self.wait(0.5)
        self.clear()

        self.heading(2)
        axes = k_axes().move_to(LEFT * 3.6 + DOWN * 1.1)
        k = ValueTracker(6)
        left = left_piece(axes)
        right = always_redraw(lambda: right_piece(axes, k.get_value()))
        k_label = always_redraw(
            lambda: MathTex(f"k = {round(k.get_value())}", font_size=40, color=ACCENT).next_to(axes, UP, 0.3)
        )
        top = MathTex(r"\lim_{x \to 1^-} f(x)", "=", r"\lim_{x \to 1^+} f(x)", "=", "f(1)", font_size=40)
        vals = VGroup(*(MathTex(v, font_size=48) for v in ("3", "=", "3", "=", "3")))
        result = MathTex(r"\Rightarrow\ f \text{ er kontinuerlig i } x = 1", font_size=44)
        col = VGroup(top, vals, result).arrange(DOWN, buff=0.5).move_to(RIGHT * 3.4 + DOWN * 0.3)
        for v, part in zip(vals, top):
            v.set_x(part.get_x())
        result_box = SurroundingRectangle(result, color=ACCENT, buff=0.2, corner_radius=0.08)
        with self.voiceover(
            f"{mark('jump')}På grafen ser du det. Med k lik seks hopper grafen fra tre til fem. {mark('join')}Med k "
            "lik fire starter den høyre delen i fire minus én, altså tre, akkurat der den venstre slutter. "
            f"{mark('check')}Kontroll: grenseverdien fra venstre er tre, grenseverdien fra høyre er tre, og f av én "
            f"er tre. {mark('ok')}Alle tre er like, så f er kontinuerlig i x lik én."
        ):
            self.wait_until_bookmark("jump")
            first, first_label = right_piece(axes, 6), k_label.copy().clear_updaters()
            self.play(Create(axes), Create(left[0]), FadeIn(left[1]), Create(first[0]), FadeIn(first[1]),
                      FadeIn(first_label), run_time=1.5)
            self.remove(*first, first_label)  # the animations added first's parts one by one
            self.add(right, k_label)  # the same picture, now following k
            self.wait_until_bookmark("join")
            self.play(k.animate.set_value(4), run_time=2)
            self.play(Flash(axes.c2p(1, 3), color=ACCENT, flash_radius=0.35))
            self.wait_until_bookmark("check")
            self.play(FadeIn(top), run_time=0.8)
            self.play(LaggedStart(*(FadeIn(v, shift=DOWN * 0.15) for v in vals), lag_ratio=0.3), run_time=1.5)
            self.wait_until_bookmark("ok")
            self.play(Write(result), Create(result_box))
        for m in (right, k_label):
            m.clear_updaters()
        self.wait(0.5)
        self.clear()

    # --- 3 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(3)
        axes = k_axes().move_to(LEFT * 3.6 + DOWN * 1.1)
        left, right = left_piece(axes), right_piece(axes, 6)
        cases = MathTex(K_CASES % "6", font_size=38).next_to(axes, UP, 0.3).align_to(axes, LEFT)
        wrong = VGroup(
            MathTex(r"\lim_{x \to 1^+} f(x) = 5 \qquad f(1) = 5", font_size=42, color=RED),
            MathTex(r"\Rightarrow\ \text{kontinuerlig?}", font_size=42, color=RED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        why = Text("samme del, 6 − x: alltid like", font_size=28, color=MUTED)
        right_ans = VGroup(
            MathTex(r"\lim_{x \to 1^-} f(x) = 3 \neq 5", font_size=42, color=GREEN),
            MathTex(r"\Rightarrow\ x = 1 \text{ er et bruddpunkt}", font_size=42, color=GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        col = VGroup(wrong, why, right_ans).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(RIGHT * 3.3 + DOWN * 0.3)
        lv = level(axes, 1, 3)
        with self.voiceover(
            "Den første feilen er å sjekke bare én side. "
            f"{mark('wrong')}Ta k lik seks. Noen regner ut grenseverdien fra høyre, som er fem, og f av én, som også "
            f"er fem. De er like, og så svarer de at f er kontinuerlig. {mark('why')}Men grenseverdien fra høyre og "
            f"f av én kommer fra samme del, seks minus x. Derfor blir de like uansett. {mark('left')}Det er venstre "
            "side som avslører hoppet. Fra venstre går f av x mot tre, og tre er ikke fem. Så x lik én er et "
            "bruddpunkt."
        ):
            self.play(Create(axes), Create(left[0]), Create(right[0]), FadeIn(cases), run_time=1.5)
            self.play(FadeIn(left[1]), FadeIn(right[1]))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong), run_time=1.6)
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("why")
            self.play(FadeIn(why, shift=UP * 0.1), Indicate(right[0], color=ACCENT))
            self.wait_until_bookmark("left")
            self.slide(axes, lambda x: x + 2, -0.7, 0.96, run_time=1.5)
            self.play(Create(lv), Write(right_ans), run_time=1.5)
            self.play(Create(SurroundingRectangle(right_ans, color=GREEN, buff=0.15)))
        self.clear()

        self.heading(3)
        axes = k_axes().move_to(LEFT * 3.6 + DOWN * 1.1)
        g_left = axes.plot(lambda x: x + 2, x_range=[-1, 1], color=FG, stroke_width=5)
        g_right = axes.plot(lambda x: 4 - x, x_range=[1, 3.8], color=FG, stroke_width=5)
        g_hole, g_dot = hole(axes.c2p(1, 3)), closed(axes.c2p(1, 5))
        g_cases = MathTex(
            r"g(x) = \begin{cases} x + 2, & x < 1 \\ 5, & x = 1 \\ 4 - x, & x > 1 \end{cases}", font_size=36
)
        wrong2 = VGroup(
            MathTex(r"\lim_{x \to 1^-} g(x) = 3 = \lim_{x \to 1^+} g(x)", font_size=42, color=RED),
            MathTex(r"\Rightarrow\ \text{kontinuerlig?}", font_size=42, color=RED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        right2 = VGroup(
            MathTex(r"g(1) = 5 \neq 3", font_size=42, color=GREEN),
            MathTex(r"\Rightarrow\ x = 1 \text{ er et bruddpunkt}", font_size=42, color=GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        fix = Text("Sjekk alle tre: venstre, høyre og f(a)", font_size=28, color=MUTED)
        col2 = VGroup(g_cases, wrong2, right2, fix).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        col2.move_to(RIGHT * 3.4 + DOWN * 0.2)
        fit(col2, 6.6)
        with self.voiceover(
            f"Den andre feilen er å glemme f av a. {mark('g')}Se på funksjonen g. Den er x pluss to til venstre for "
            "én og fire minus x til høyre, men akkurat i x lik én er den definert som fem. "
            f"{mark('wrong')}Fra venstre går den mot tre, og fra høyre går den også mot tre. Grenseverdiene er like, "
            f"men det holder ikke. {mark('fa')}g av én er fem, ikke tre. Grafen har et hull i punktet én, tre, og "
            f"funksjonsverdien ligger alene oppe i fem. {mark('fix')}Sjekk derfor alltid alle tre: venstre, høyre "
            "og f av a."
        ):
            self.wait_until_bookmark("g")
            self.play(Create(axes), FadeIn(g_cases), run_time=1.2)
            self.play(Create(g_left), Create(g_right), FadeIn(g_hole), run_time=1.2)
            self.play(GrowFromCenter(g_dot))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong2), run_time=1.6)
            self.play(Create(Cross(wrong2, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("fa")
            self.play(Write(right2), Indicate(g_dot, color=ACCENT, scale_factor=1.6), run_time=1.5)
            self.play(Create(SurroundingRectangle(right2, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("fix")
            self.play(FadeIn(fix, shift=UP * 0.1))
        self.clear()

    # --- 4 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(4)
        source = VGroup(
            Text("Eksamen R1 vår 2025 · Del 1 · Oppgave 5a", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        task = VGroup(
            MarkupText("Funksjonen <i>f</i> er gitt ved", font_size=30),
            MathTex(r"f(x) = \begin{cases} x^2 + 2, & x < 0 \\ 2e^x, & x \geq 0 \end{cases}", font_size=46),
            MarkupText("a)   Avgjør om <i>f</i> er kontinuerlig i <i>x</i> = 0.", font_size=30),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        task[1].shift(RIGHT * 0.8)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.5)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra R1 våren 2025. Den er fra del 1, så du har ingen hjelpemidler. "
            f"{mark('task')}Funksjonen f er gitt ved x i andre pluss to når x er mindre enn null, og to e opphøyd i "
            f"x når x er større enn eller lik null. {mark('a')}Avgjør om f er kontinuerlig i x lik null. Sett "
            "gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task[:2]), run_time=2)
            self.wait_until_bookmark("a")
            self.play(FadeIn(task[2], shift=UP * 0.1))
        self.wait(1)
        self.clear()

        self.heading(4)
        axes = Axes(
            x_range=[-2, 1.5, 1], y_range=[0, 7, 1], x_length=4.6, y_length=4.8,
            axis_config={"color": AXIS, "font_size": 24},
        ).move_to(RIGHT * 3.9 + DOWN * 1.0)
        axes.x_axis.add_numbers([-2, -1, 1], font_size=24)
        axes.y_axis.add_numbers([4, 6], font_size=24)  # not 2: the graph meets the y-axis there

        def para(x):
            return x * x + 2

        def expo(x):
            return 2 * np.exp(x)

        g_left = axes.plot(para, x_range=[-2, 0], color=FG, stroke_width=5)
        g_right = axes.plot(expo, x_range=[0, np.log(3)], color=FG, stroke_width=5)  # up to y = 6
        g_cases = MathTex(r"f(x) = \begin{cases} x^2 + 2, & x < 0 \\ 2e^x, & x \geq 0 \end{cases}", font_size=36)
        g_cases.next_to(axes, UP, 0.25)
        joint = closed(axes.c2p(0, 2)).set_color(ACCENT)
        joint_lab = MathTex(r"(0,\ 2)", font_size=34, color=ACCENT).next_to(axes.c2p(0, 2), DR, 0.3)
        steps = VGroup(
            MathTex(r"\lim_{x \to 0^-} f(x) = 0^2 + 2 = 2", font_size=42),
            MathTex(r"\lim_{x \to 0^+} f(x) = 2e^0 = 2 \cdot 1 = 2", font_size=42),
            VGroup(MathTex(r"f(0) = 2e^0 = 2", font_size=42),
                   MathTex(r"\text{fordi } x \geq 0", font_size=32, color=MUTED)).arrange(RIGHT, buff=0.5),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        answer = MathTex(r"2 = 2 = 2 \;\Rightarrow\; f \text{ er kontinuerlig i } x = 0", font_size=40)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.2, corner_radius=0.08)
        col = VGroup(steps, VGroup(answer_box, answer)).arrange(DOWN, aligned_edge=LEFT, buff=0.6)
        col.move_to(LEFT * 2.9 + DOWN * 0.3)
        fit(col, 6.9)
        with self.voiceover(
            f"{mark('sk')}Skjøtepunktet er x lik null. Begge delene henger sammen der de gjelder, så det er bare der "
            f"du må sjekke. {mark('left')}Fra venstre bruker vi x i andre pluss to. Når x går mot null, går den mot "
            f"null pluss to, altså to. {mark('right')}Fra høyre bruker vi to e opphøyd i x. e opphøyd i null er én, "
            "så den går mot to ganger én, som er to."
        ):
            self.play(Create(axes), FadeIn(g_cases), run_time=1)
            self.play(Create(g_left), Create(g_right), run_time=1.2)
            self.wait_until_bookmark("left")
            ldot = self.slide(axes, para, -1.7, -0.04, run_time=1.5)
            self.play(Write(steps[0]), run_time=1.5)
            self.wait_until_bookmark("right")
            rdot = self.slide(axes, expo, 0.95, 0.04, run_time=1.5)
            self.play(Write(steps[1]), run_time=1.5)
        with self.voiceover(
            f"{mark('fa')}f av null finner du i delen med likhetstegnet. Det er den høyre: to e opphøyd i null, "
            f"altså også to. {mark('ans')}Alle tre er lik to, så f er kontinuerlig i x lik null. {mark('graph')}På "
            "grafen ser du at parabelen og eksponentialkurven møtes i punktet null, to."
        ):
            self.wait_until_bookmark("fa")
            self.play(Write(steps[2]), run_time=1.5)
            self.wait_until_bookmark("ans")
            self.play(Write(answer), Create(answer_box))
            self.wait_until_bookmark("graph")
            self.play(FadeOut(ldot), FadeOut(rdot), GrowFromCenter(joint), FadeIn(joint_lab))
            self.play(Flash(joint, color=ACCENT, flash_radius=0.35))
        self.wait(0.5)
        self.clear()

    # --- 5 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(5)
        card = self.rule_card(52, 9).shift(UP * 1.7)
        recap = VGroup(
            MathTex(r"\text{1. Finn skjøtepunktet } a", font_size=36),
            MathTex(r"\text{2. Grensen fra venstre: bruk den venstre delen}", font_size=36),
            MathTex(r"\text{3. Grensen fra høyre: bruk den høyre delen}", font_size=36),
            MathTex(r"\text{4. } f(a)\text{: bruk delen med likhetstegnet}", font_size=36),
            MathTex(r"\text{5. Alle tre like: kontinuerlig. Ellers: bruddpunkt}", font_size=36),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(card, DOWN, 0.5)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.4)
        fit(more, config.frame_width - 1)
        with self.voiceover(
            "Kort oppsummert: f er kontinuerlig i a når grenseverdien fra venstre, grenseverdien fra høyre og f av "
            f"a er like. {mark('s1')}Finn skjøtepunktet. {mark('s2')}Regn ut grensen fra venstre med den venstre "
            f"delen, {mark('s3')}og grensen fra høyre med den høyre. {mark('s4')}f av a finner du i delen med "
            f"likhetstegnet. {mark('s5')}Er alle tre like, er f kontinuerlig. Ellers er punktet et bruddpunkt. "
            f"{mark('next')}Om funksjonen i tillegg er deriverbar, altså uten knekk i skjøtepunktet, ser vi på i en "
            f"egen video. {mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel "
            "Lærings pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(card[0]), Write(card[1]))
            for i in range(1, 6):
                self.wait_until_bookmark(f"s{i}")
                self.play(FadeIn(recap[i - 1], shift=RIGHT * 0.2), run_time=0.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)

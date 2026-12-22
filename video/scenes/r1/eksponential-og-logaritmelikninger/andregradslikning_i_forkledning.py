"""Andregradslikning i forkledning · Matematikk R1 · Potenser og logaritmer · Eksponential- og logaritmelikninger.

Content: server/knowledge_base/r1/potenser-og-logaritmer/eksponential-og-logaritmelikninger.md, rule
«Andregradslikning i forkledning», with the topic's key point «Med u = e^x må u > 0».
Exam task: Eksamen R1 vår 2024 (REA3056, LK20), del 1, oppgave 2, Utdanningsdirektoratet, PDF page 11.
The solutions are our own. Every step on screen was checked with sympy: e^(2x) = (e^x)²;
e^(2x) − 4e^x + 3 = 0 with u = e^x is u² − 4u + 3 = (u − 1)(u − 3), so u = 1 or 3, and x = ln 1 = 0 or
x = ln 3 ≈ 1,1, the zeros of y = e^(2x) − 4e^x + 3 (minimum −1 at x = ln 2, y → 3 to the left, y = 4 at
x = ln(2 + √5)); (ln x)² − 3 ln x + 2 = 0 with u = ln x is (u − 1)(u − 2), so x = e or e², and both make
the left side 1 − 3 + 2 = 0 and 4 − 6 + 2 = 0; e^(2x) + e^x − 6 = 0 gives (u + 3)(u − 2), u = −3
(rejected, e^x > 0) or u = 2, x = ln 2; ln x = −1 gives x = e^(−1); (ln e)² = 1 while ln e² = 2, and
ln x² = 2 ln x; the exam's (ln x)² − ln x = 6: u² − u − 6 = 0, u = (1 ± √(1 + 24))/2 = (1 ± 5)/2 = 3 or −2,
3² − 3 = 6 and (−2)² − (−2) = 6, x = e³ or x = e^(−2) = 1/e², and both satisfy the original equation.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

S=scenes/r1/eksponential-og-logaritmelikninger/andregradslikning_i_forkledning.py
Draft (silent, free):  DRAFT=1 ./render.sh $S AndregradslikningIForkledning
With voice:            ./render.sh $S AndregradslikningIForkledning
Final:                 ./render.sh $S AndregradslikningIForkledning final
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

# The rule as the KB writes it: left side, the substitution over the arrow, right side.
RULES = [
    (r"e^{2x} + p\,e^{x} + q = 0", r"u = e^{x}", r"u^2 + pu + q = 0"),
    (r"(\ln x)^2 + p\ln x + q = 0", r"u = \ln x", r"u^2 + pu + q = 0"),
]
TITLE = "Hvordan løser du en andregradslikning i forkledning? | R1 matematikk"  # the default «Hva er …?» reads oddly
TOPIC_URL = "enkellaering.no/pensum/r1/potenser-og-logaritmer/eksponential-og-logaritmelikninger"
AGENDA = [
    "Kjenn igjen forkledningen",
    "Eksempel med eksponentiallikning",
    "Eksempel med logaritmelikning",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]
# Parts of a calculation that are the substituted expression or u: drawn in the accent colour.
SUBSTITUTED = {r"e^{x}", r"(e^{x})^2", r"\ln x", r"(\ln x)^2", "u", "u^2"}
# The intro's example, reused in chapter 2.
DISGUISED = [
    (r"e^{2x} - 4e^{x} + 3", "=", "0"),
    (r"(e^{x})^2", r"- 4", r"e^{x}", r"+ 3", "=", "0"),
    ("u^2", r"- 4", "u", r"+ 3", "=", "0"),
]
X_TOP = np.log(2 + np.sqrt(5))  # y = e^(2x) − 4e^x + 3 leaves the top of the axes (y = 4) here


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def align_eq(rows: VGroup, index: int = 1) -> VGroup:
    """Line the rows up on part `index` of each MathTex."""
    for row in rows[1:]:
        row.shift(RIGHT * (rows[0][index].get_x() - row[index].get_x()))
    return rows


def steps(rows: list[tuple[str, ...]], font_size: float, buff: float) -> VGroup:
    """A calculation, one MathTex per line, lined up on each line's first «=» part; u and what it replaces in accent."""
    group = VGroup(*(MathTex(*r, font_size=font_size) for r in rows)).arrange(DOWN, buff=buff)
    for m, r in zip(group, rows):
        for part, tex in zip(m, r):
            if tex in SUBSTITUTED:
                part.set_color(ACCENT)
    x0 = group[0][rows[0].index("=")].get_x()
    for m, r in zip(group[1:], rows[1:]):
        m.shift(RIGHT * (x0 - m[r.index("=")].get_x()))
    return group


def back_rows(rows: list[tuple[str, str]], font_size: float, buff: float) -> VGroup:
    """«e^x = 1 ⇒ x = 0»: one line per value of u, lined up on the arrow."""
    group = VGroup(*(MathTex(lhs, r"\;\Rightarrow\;", rhs, font_size=font_size) for lhs, rhs in rows))
    return align_eq(group.arrange(DOWN, buff=buff))


def rules(font_size: float, buff: float) -> VGroup:
    group = VGroup(*(MathTex(lhs, rf"\;\xrightarrow{{\;{sub}\;}}\;", rhs, font_size=font_size)
                     for lhs, sub, rhs in RULES))
    return align_eq(group.arrange(DOWN, buff=buff))


def notes_beside(calc: VGroup, notes: list[Mobject | None], buff: float = 0.9) -> VGroup:
    """A note to the right of each line after the first (None: no note on that line)."""
    shown = VGroup()
    for note, row in zip(notes, calc[1:]):
        if note is not None:
            shown.add(note.next_to(calc, RIGHT, buff).match_y(row))
    return shown


def note(text: str) -> Mobject:
    return Text(text, font_size=26, color=MUTED)


def sub_note(tex: str) -> Mobject:
    return MathTex(tex, font_size=38, color=ACCENT)


def disguise_graph() -> tuple[Axes, Mobject, Mobject]:
    """y = e^(2x) − 4e^x + 3 on x from −2 to 2, with its label. It crosses the x-axis at 0 and ln 3."""
    axes = Axes(
        x_range=[-2, 2, 1], y_range=[-2, 4, 1], x_length=5.4, y_length=5.0,
        axis_config={"color": AXIS, "decimal_number_config": {"num_decimal_places": 0}},  # «2», not «2.0»
    )
    axes.x_axis.add_numbers([-2, -1, 2], font_size=22)  # 1 sits where the curve dips under the axis
    axes.y_axis.add_numbers([-1, 1, 2, 3, 4], font_size=22)
    curve = axes.plot(lambda x: np.exp(2 * x) - 4 * np.exp(x) + 3, x_range=[-2, X_TOP], color=FG, stroke_width=5)
    label = MathTex(r"y = e^{2x} - 4e^{x} + 3", font_size=32).next_to(axes, UP, 0.15)
    return axes, curve, label


class AndregradslikningIForkledning(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.recognise()
        self.exp_example()
        self.ln_example()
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

    # --- intro: e^(2x) − 4e^x + 3 = 0 takes off its disguise; then the agenda ---------------

    def intro(self):
        left = fit(steps(DISGUISED, 50, 0.7), 6.2).move_to(LEFT * 3.5 + DOWN * 0.2)
        u_note = MathTex(r"u = e^{x}", font_size=36, color=ACCENT).next_to(left[2], DOWN, 0.5)

        title = VGroup(
            Text("Andregradslikning", font_size=60, weight=BOLD), Text("i forkledning", font_size=60, weight=BOLD),
        ).arrange(DOWN, buff=0.2)
        fit(title, 6.2)
        sub = fit(Text("Matematikk R1 · Potenser og logaritmer", font_size=26, color=MUTED), 6.2)
        # The two substitutions only: the whole rule is too wide to read in half the frame.
        card_rules = MathTex(r"u = e^{x}", r"\quad\text{eller}\quad", r"u = \ln x", font_size=50)
        card = SurroundingRectangle(card_rules, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, card_rules)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.5 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(left[0], right, brand)

        with self.voiceover(
            "Denne likningen ser vanskelig ut: e opphøyd i to x, minus fire e opphøyd i x, pluss tre, er lik null. "
            f"{mark('sq')}Men e opphøyd i to x er det samme som e opphøyd i x, i andre. "
            f"{mark('u')}Kaller du e opphøyd i x for u, står det u i andre minus fire u pluss tre lik null. "
            f"{mark('rule')}Det er en vanlig andregradslikning, bare i forkledning. Og den kan du løse."
        ):
            self.play(Indicate(left[0], color=ACCENT, scale_factor=1.05), run_time=1.2)
            self.wait_until_bookmark("sq")
            self.play(TransformFromCopy(left[0], left[1]), run_time=1.5)
            self.wait_until_bookmark("u")
            self.play(TransformFromCopy(left[1], left[2]), FadeIn(u_note, shift=UP * 0.1), run_time=1.5)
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
            f"I denne videoen ser vi først {mark('r1')}hvordan du kjenner igjen forkledningen. "
            f"{mark('r2')}Så løser vi et eksempel med e opphøyd i x, {mark('r3')}og ett med l-n av x. "
            f"{mark('r4')}Vi ser på feilene som koster flest poeng, {mark('r5')}løser en ekte eksamensoppgave, "
            f"{mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(left[:3], u_note, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · kjenn igjen forkledningen -----------------------------------------------------

    def recognise(self):
        self.section(1)
        exp_head = Text("e-potenser", font_size=30, color=MUTED)
        exp_sq = MathTex(r"e^{2x}", "=", r"e^{x \cdot 2}", "=", r"(e^{x})^2", font_size=54)
        exp_sq[4].set_color(ACCENT)
        exp_why = MathTex(r"(a^m)^n = a^{m \cdot n}", font_size=36, color=MUTED)
        exp_u = MathTex(r"u = e^{x}", r"\;\Rightarrow\;", r"e^{2x} = u^2", font_size=46)
        exp_u[0].set_color(ACCENT)
        ln_head = Text("Logaritmer", font_size=30, color=MUTED)
        ln_sq = MathTex(r"(\ln x)^2", "=", r"\ln x \cdot \ln x", font_size=54)
        ln_sq[0].set_color(ACCENT)
        ln_why = Text("kvadratet står der allerede", font_size=26, color=MUTED)
        ln_u = MathTex(r"u = \ln x", r"\;\Rightarrow\;", r"(\ln x)^2 = u^2", font_size=46)
        ln_u[0].set_color(ACCENT)
        cols = VGroup(
            VGroup(exp_head, exp_sq, exp_why, exp_u).arrange(DOWN, buff=0.4),
            VGroup(ln_head, ln_sq, ln_why, ln_u).arrange(DOWN, buff=0.4),
        ).arrange(RIGHT, buff=1.4, aligned_edge=UP).move_to(UP * 0.35)
        fit(cols, config.frame_width - 1.2)
        pattern = VGroup(
            Text("Begge blir", font_size=30), MathTex(r"u^2 + pu + q = 0", font_size=50, color=ACCENT),
        ).arrange(RIGHT, buff=0.3).to_edge(DOWN, buff=0.7)
        with self.voiceover(
            "Hvordan kjenner du igjen en andregradslikning i forkledning? Se etter det samme uttrykket to ganger: "
            f"én gang i andre, og én gang alene. {mark('exp')}Med e-potenser er uttrykket e opphøyd i x. "
            "e opphøyd i to x ser ikke ut som et kvadrat, men det er e opphøyd i x, i andre. "
            f"{mark('why')}Skriv to x som x ganger to. Potensregelen sier at a opphøyd i m, opphøyd i n, er a "
            "opphøyd i m ganger n, så e opphøyd i x ganger to er e opphøyd i x, i andre. "
            f"{mark('u1')}Setter du u lik e opphøyd i x, blir e opphøyd i to x lik u i andre."
        ):
            self.play(FadeIn(exp_head))
            self.wait_until_bookmark("exp")
            self.play(Write(exp_sq), run_time=1.8)
            self.wait_until_bookmark("why")
            self.play(FadeIn(exp_why, shift=UP * 0.1))
            self.wait_until_bookmark("u1")
            self.play(Write(exp_u), run_time=1.4)

        with self.voiceover(
            f"{mark('ln')}Med logaritmer er uttrykket l-n av x. Der står kvadratet rett foran deg: l-n av x, i "
            f"andre, er l-n av x ganger l-n av x. {mark('u2')}Med u lik l-n av x blir det u i andre. "
            f"{mark('pat')}I begge tilfellene får du en vanlig andregradslikning i u."
        ):
            self.wait_until_bookmark("ln")
            self.play(FadeIn(ln_head), Write(ln_sq), FadeIn(ln_why), run_time=1.8)
            self.wait_until_bookmark("u2")
            self.play(Write(ln_u), run_time=1.4)
            self.wait_until_bookmark("pat")
            self.play(FadeIn(pattern, shift=UP * 0.15))
        self.clear()

        self.heading(1)
        big = fit(rules(52, 0.55), config.frame_width - 2.0).move_to(UP * 1.0)
        box = SurroundingRectangle(big, color=ACCENT, buff=0.35, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recipe = VGroup(*(Text(f"{i}. {t}", font_size=30, color=MUTED) for i, t in enumerate((
            "Bytt ut uttrykket med u",
            "Løs andregradslikningen for u",
            "Sett tilbake, og løs for x",
        ), 1))).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        recipe_head = Text("Oppskrift", font_size=30, color=ACCENT)
        VGroup(recipe_head, recipe).arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(box, DOWN, 0.6)
        with self.voiceover(
            f"Slik ser regelen ut. {mark('r1')}Står det e opphøyd i to x, pluss p ganger e opphøyd i x, pluss q, "
            f"lik null, setter du u lik e opphøyd i x. {mark('r2')}Står det l-n av x i andre, pluss p l-n av x, "
            "pluss q, setter du u lik l-n av x. Begge blir u i andre pluss p u pluss q lik null. "
            f"{mark('s1')}Oppskriften har tre steg. Bytt ut uttrykket med u, {mark('s2')}løs andregradslikningen "
            f"for u, {mark('s3')}og sett tilbake for å finne x. Det siste steget glemmer mange."
        ):
            self.wait_until_bookmark("r1")
            self.play(FadeIn(box), Write(big[0]), run_time=1.5)
            self.wait_until_bookmark("r2")
            self.play(Write(big[1]), run_time=1.5)
            self.wait_until_bookmark("s1")
            self.play(FadeIn(recipe_head), FadeIn(recipe[0], shift=RIGHT * 0.2), recipe[0].animate.set_color(FG))
            self.wait_until_bookmark("s2")
            self.play(FadeIn(recipe[1], shift=RIGHT * 0.2), recipe[1].animate.set_color(FG))
            self.wait_until_bookmark("s3")
            self.play(FadeIn(recipe[2], shift=RIGHT * 0.2), recipe[2].animate.set_color(FG))
            self.play(Indicate(recipe[2], color=ACCENT, scale_factor=1.05))
        self.clear()

    # --- 2 · eksempel med eksponentiallikning ----------------------------------------------

    def exp_example(self):
        self.section(2)
        calc = steps(DISGUISED + [
            (r"(u - 1)(u - 3)", "=", "0"),
            ("u", "=", "1", r"\ \text{ eller }\ ", "u", "=", "3"),
        ], 52, 0.42).move_to(LEFT * 2.0 + DOWN * 0.35)
        notes = notes_beside(calc, [
            MathTex(r"e^{2x} = (e^{x})^2", font_size=38, color=MUTED), sub_note(r"u = e^{x}"),
            note("faktoriser"), note("en faktor er null"),
        ])
        box = SurroundingRectangle(calc[4], color=ACCENT, buff=0.15, corner_radius=0.08)
        with self.voiceover(
            "La oss løse likningen fra starten. "
            f"{mark('sq')}Skriv først e opphøyd i to x som e opphøyd i x, i andre. "
            f"{mark('u')}Sett så u lik e opphøyd i x. Da står det u i andre minus fire u pluss tre lik null. "
            f"{mark('fac')}Den kan du faktorisere. Du trenger to tall som ganget blir tre, og lagt sammen blir "
            "minus fire. Det er minus én og minus tre. a-b-c-formelen gir det samme. "
            f"{mark('u13')}Et produkt er null når en av faktorene er null, så u er én eller tre."
        ):
            self.play(Write(calc[0]))
            for i, key in enumerate(("sq", "u", "fac", "u13"), 1):
                self.wait_until_bookmark(key)
                self.play(Write(calc[i]), FadeIn(notes[i - 1], shift=LEFT * 0.15))
            self.play(Create(box))
        self.clear()

        self.heading(2)
        u_vals = MathTex(r"u = 1 \ \text{ eller }\ u = 3", font_size=44, color=MUTED)
        head = Text("Tilbake til x", font_size=30, color=ACCENT)
        back = back_rows([(r"e^{x} = 1", r"x = \ln 1 = 0"), (r"e^{x} = 3", r"x = \ln 3")], 50, 0.5)
        for row in back:
            row[0][:2].set_color(ACCENT)  # e^x, which u stood for
        approx = MathTex(r"\ln 3 \approx 1{,}1", font_size=40, color=MUTED)
        left = VGroup(u_vals, head, back, approx).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(LEFT * 3.5)
        answer = SurroundingRectangle(back, color=ACCENT, buff=0.2, corner_radius=0.08)

        axes, curve, label = disguise_graph()
        VGroup(axes, curve, label).move_to(RIGHT * 3.4 + DOWN * 0.3)
        zeros = VGroup(*(Dot(axes.c2p(x, 0), radius=0.1, color=ACCENT) for x in (0, np.log(3))))
        zero_labels = VGroup(
            MathTex("0", font_size=30, color=ACCENT).next_to(zeros[0], DL, 0.08),
            MathTex(r"\ln 3", font_size=30, color=ACCENT).next_to(zeros[1], DR, 0.08),
        )
        with self.voiceover(
            f"Nå kommer steget mange glemmer: u er ikke svaret. {mark('back')}Vi satte u lik e opphøyd i x, så nå "
            f"løser du én likning for hver verdi av u. {mark('one')}e opphøyd i x lik én gir x lik l-n av én, "
            f"som er null. {mark('three')}e opphøyd i x lik tre gir x lik l-n av tre, omtrent én komma én."
        ):
            self.play(FadeIn(u_vals))
            self.wait_until_bookmark("back")
            self.play(FadeIn(head, shift=RIGHT * 0.2))
            self.wait_until_bookmark("one")
            self.play(Write(back[0]), run_time=1.4)
            self.wait_until_bookmark("three")
            self.play(Write(back[1]), run_time=1.4)
            self.play(FadeIn(approx), Create(answer))

        with self.voiceover(
            f"{mark('graph')}Grafen til venstresiden bekrefter det. {mark('zeros')}Den skjærer x-aksen nøyaktig "
            "to steder: i null og i l-n av tre."
        ):
            self.wait_until_bookmark("graph")
            self.play(Create(axes), Create(curve), FadeIn(label), run_time=2)
            self.wait_until_bookmark("zeros")
            self.play(LaggedStart(*(GrowFromCenter(d) for d in zeros), lag_ratio=0.4), FadeIn(zero_labels))
            self.remove(*zeros)  # LaggedStart added the dots one by one, not their group
            self.add(zeros)
        self.wait(0.5)
        self.clear()

    # --- 3 · eksempel med logaritmelikning -------------------------------------------------

    def ln_example(self):
        self.section(3)
        calc = steps([
            (r"(\ln x)^2", r"- 3", r"\ln x", r"+ 2", "=", "0"),
            ("u^2", r"- 3", "u", r"+ 2", "=", "0"),
            (r"(u - 1)(u - 2)", "=", "0"),
            ("u", "=", "1", r"\ \text{ eller }\ ", "u", "=", "2"),
        ], 54, 0.45).move_to(LEFT * 2.0 + DOWN * 0.3)
        notes = notes_beside(calc, [sub_note(r"u = \ln x"), note("faktoriser"), note("en faktor er null")])
        box = SurroundingRectangle(calc[3], color=ACCENT, buff=0.15, corner_radius=0.08)
        with self.voiceover(
            "Med l-n av x går det på samme måte. Se på l-n av x i andre, minus tre l-n av x, pluss to, lik null. "
            f"{mark('u')}Sett u lik l-n av x. Da står det u i andre minus tre u pluss to lik null. "
            f"{mark('fac')}To tall som ganget blir to, og lagt sammen blir minus tre: minus én og minus to. "
            f"{mark('u12')}Så u er én eller to."
        ):
            self.play(Write(calc[0]))
            for i, key in enumerate(("u", "fac", "u12"), 1):
                self.wait_until_bookmark(key)
                self.play(Write(calc[i]), FadeIn(notes[i - 1], shift=LEFT * 0.15))
            self.play(Create(box))
        self.clear()

        self.heading(3)
        rule = MathTex(r"\ln x = c \;\Leftrightarrow\; x = e^{c}", font_size=44, color=MUTED)
        head = Text("Tilbake til x", font_size=30, color=ACCENT)
        back = back_rows([(r"\ln x = 1", "x = e"), (r"\ln x = 2", "x = e^2")], 54, 0.5)
        for row in back:
            row[0][:3].set_color(ACCENT)  # ln x, which u stood for
        left = VGroup(head, back, rule).arrange(DOWN, buff=0.55, aligned_edge=LEFT).move_to(LEFT * 3.6 + DOWN * 0.2)
        answer = SurroundingRectangle(back, color=ACCENT, buff=0.2, corner_radius=0.08)
        check_head = Text("Kontroll", font_size=30, color=MUTED)
        checks = VGroup(
            MathTex(r"x = e:", r"\quad 1^2 - 3 \cdot 1 + 2 = 0", font_size=42),
            MathTex(r"x = e^2:", r"\quad 2^2 - 3 \cdot 2 + 2 = 0", font_size=42),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        right = VGroup(check_head, checks).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(RIGHT * 3.3 + DOWN * 0.2)
        with self.voiceover(
            f"{mark('rule')}Tilbake til x. l-n av x lik c betyr at x er e opphøyd i c. "
            f"{mark('one')}l-n av x lik én gir x lik e. {mark('two')}l-n av x lik to gir x lik e i andre."
        ):
            self.play(FadeIn(head))
            self.wait_until_bookmark("rule")
            self.play(FadeIn(rule))
            self.wait_until_bookmark("one")
            self.play(Write(back[0]))
            self.wait_until_bookmark("two")
            self.play(Write(back[1]))
            self.play(Create(answer))

        with self.voiceover(
            f"Sjekk gjerne svarene. {mark('c1')}Med x lik e er l-n av x lik én, og én minus tre pluss to er null. "
            f"{mark('c2')}Med x lik e i andre er l-n av x lik to, og fire minus seks pluss to er også null."
        ):
            self.play(FadeIn(check_head))
            self.wait_until_bookmark("c1")
            self.play(Write(checks[0]), run_time=1.5)
            self.wait_until_bookmark("c2")
            self.play(Write(checks[1]), run_time=1.5)
        self.clear()

    # --- 4 · vanlige feil -------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        task = MathTex(r"e^{2x} - 4e^{x} + 3 = 0", font_size=44, color=MUTED)
        wrong = VGroup(Text("Svar:", font_size=34, color=RED),
                       MathTex(r"u = 1 \ \text{ eller }\ u = 3", font_size=54, color=RED)).arrange(RIGHT, buff=0.3)
        why = Text("Oppgaven spør etter x, ikke u", font_size=28, color=RED)
        right = MathTex(r"e^{x} = 1 \ \text{ eller }\ e^{x} = 3", r"\;\Rightarrow\;",
                        r"x = 0 \ \text{ eller }\ x = \ln 3", font_size=50, color=GREEN)
        fit(right, config.frame_width - 1.5)
        VGroup(task, VGroup(wrong, why).arrange(DOWN, buff=0.3), right).arrange(DOWN, buff=0.7).shift(DOWN * 0.2)
        with self.voiceover(
            "Den vanligste feilen er å stoppe for tidlig. "
            f"{mark('wrong')}Du har løst andregradslikningen, fått u lik én eller tre, og skriver det som svar. "
            f"{mark('why')}Men oppgaven spør etter x. u er bare en hjelpevariabel. "
            f"{mark('right')}Sett tilbake: e opphøyd i x er én eller tre, så x er null eller l-n av tre."
        ):
            self.play(FadeIn(task))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong))
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("why")
            self.play(FadeIn(why))
            self.wait_until_bookmark("right")
            self.play(Write(right), run_time=1.8)
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
        self.clear()

        self.heading(4)
        task = MathTex(r"e^{2x} + e^{x} - 6 = 0", r"\;\Rightarrow\;", r"(u + 3)(u - 2) = 0", r"\;\Rightarrow\;",
                       r"u = -3 \ \text{ eller }\ u = 2", font_size=42)
        fit(task, config.frame_width - 1.2)
        wrong = MathTex(r"e^{x} = -3", r"\;\Rightarrow\;", r"x = \ln(-3)", font_size=54, color=RED)
        why = MathTex(r"e^{x} > 0 \text{ for alle } x", font_size=40, color=MUTED)
        why_note = Text("u = −3 forkastes", font_size=28, color=RED)
        right = MathTex(r"e^{x} = 2", r"\;\Rightarrow\;", r"x = \ln 2", font_size=54, color=GREEN)
        ln_ok = MathTex(r"\text{Men med } u = \ln x \text{ er negativ } u \text{ lov:}\quad \ln x = -1",
                        r"\;\Rightarrow\;", r"x = e^{-1}", font_size=38, color=MUTED)
        fit(ln_ok, config.frame_width - 1.2)
        VGroup(task, wrong, VGroup(why, why_note).arrange(RIGHT, buff=0.6), right, ln_ok)\
            .arrange(DOWN, buff=0.5).shift(DOWN * 0.3)
        with self.voiceover(
            "Den andre feilen handler om fortegn. "
            f"{mark('task')}Se på e opphøyd i to x, pluss e opphøyd i x, minus seks, lik null. Med u lik e opphøyd "
            f"i x faktoriserer du, og får u lik minus tre eller to. {mark('wrong')}Mange skriver da x lik l-n av "
            f"minus tre. {mark('why')}Men e opphøyd i x er alltid positiv, og l-n av et negativt tall finnes ikke. "
            f"Du forkaster u lik minus tre, og skriver hvorfor. {mark('right')}Bare u lik to gir en løsning: "
            f"x er l-n av to. {mark('ln')}Med u lik l-n av x er det annerledes. l-n av x kan godt være negativ: "
            "l-n av x lik minus én gir x lik e opphøyd i minus én."
        ):
            self.wait_until_bookmark("task")
            self.play(Write(task), run_time=2)
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong))
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("why")
            self.play(FadeIn(why), FadeIn(why_note))
            self.wait_until_bookmark("right")
            self.play(Write(right))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("ln")
            self.play(FadeIn(ln_ok, shift=UP * 0.1))
        self.clear()

        self.heading(4)
        neq = MathTex(r"(\ln x)^2", r"\neq", r"\ln x^2", font_size=80)
        neq[1].set_color(RED)
        sq = MathTex(r"= \ln x \cdot \ln x", font_size=44, color=MUTED).next_to(neq[0], DOWN, 0.5)
        inner = MathTex(r"= 2\ln x", font_size=44, color=MUTED).next_to(neq[2], DOWN, 0.5).match_y(sq)
        VGroup(neq, sq, inner).move_to(UP * 0.9)
        check = MathTex(r"x = e:", r"\qquad (\ln e)^2 = 1^2 = 1", r"\qquad \ln e^2 = 2", font_size=46)
        check.next_to(VGroup(sq, inner), DOWN, 0.8)
        tip = Text("Skriv parentesen når du mener kvadratet av logaritmen", font_size=28, color=ACCENT)
        tip.next_to(check, DOWN, 0.7)
        with self.voiceover(
            f"Den tredje feilen gjelder parentesen. {mark('sq')}Med parentes rundt l-n av x er det hele "
            "logaritmen som er i andre: l-n av x ganger l-n av x. Det er den som gir en andregradslikning. "
            f"{mark('in')}Uten parentes er det bare x som er i andre, inne i logaritmen. Da kommer totallet ned "
            f"foran, og det blir to l-n av x. {mark('chk')}Prøv med x lik e. Med parentes får du "
            f"én i andre, altså én. Uten parentes får du to. {mark('tip')}Skriv derfor alltid parentesen når du "
            "mener kvadratet av logaritmen."
        ):
            self.play(Write(neq), run_time=1.5)
            self.wait_until_bookmark("sq")
            self.play(FadeIn(sq, shift=DOWN * 0.1))
            self.wait_until_bookmark("in")
            self.play(FadeIn(inner, shift=DOWN * 0.1))
            self.wait_until_bookmark("chk")
            self.play(Write(check), run_time=2)
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

    # --- 5 · eksamensoppgave ----------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen R1 vår 2024 · Del 1 · Oppgave 2", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        task = VGroup(
            Text("Løs likningen.", font_size=32),
            MathTex(r"(\ln x)^2 - \ln x = 6", font_size=56),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        task[1].shift(RIGHT * 0.5)  # indented, as in the exam
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.6)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra R1 våren 2024. Den er fra del 1, så du har ingen hjelpemidler. "
            f"{mark('task')}Løs likningen: l-n av x, i andre, minus l-n av x, er lik seks. Sett gjerne videoen "
            "på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=2.5)
        self.wait(1)
        self.clear()

        self.heading(5)
        calc = steps([
            (r"(\ln x)^2", "-", r"\ln x", "=", "6"),
            ("u^2", "-", "u", "=", "6"),
            (r"u^2 - u - 6", "=", "0"),
            ("u", "=", r"\frac{1 \pm \sqrt{1 + 24}}{2}", "=", r"\frac{1 \pm 5}{2}"),
            ("u", "=", "3", r"\ \text{ eller }\ ", "u", "=", "-2"),
        ], 48, 0.35).move_to(LEFT * 2.2 + DOWN * 0.35)
        notes = notes_beside(calc, [sub_note(r"u = \ln x"), MathTex(r"-\,6", font_size=38, color=MUTED),
                                    note("abc-formelen"), None])
        box = SurroundingRectangle(calc[4], color=ACCENT, buff=0.15, corner_radius=0.08)
        with self.voiceover(
            f"{mark('u')}Sett u lik l-n av x. Da står det u i andre minus u lik seks. "
            f"{mark('zero')}Før du løser, må høyresiden være null, så trekk fra seks på begge sider. "
            f"{mark('abc')}a-b-c-formelen gir u lik én pluss minus kvadratroten av én pluss tjuefire, delt på to. "
            f"Kvadratroten av tjuefem er fem, {mark('u2')}så u er tre eller minus to."
        ):
            self.play(Write(calc[0]))
            for i, key in enumerate(("u", "zero", "abc", "u2"), 1):
                self.wait_until_bookmark(key)
                self.play(Write(calc[i]), *([FadeIn(notes[i - 1], shift=LEFT * 0.15)] if i < 4 else []), run_time=1.3)
            self.play(Create(box))
        self.wait(0.5)
        self.clear()

        self.heading(5)
        u_vals = MathTex(r"u = 3 \ \text{ eller }\ u = -2", font_size=42, color=MUTED)
        back = back_rows([(r"\ln x = 3", r"x = e^3"), (r"\ln x = -2", r"x = e^{-2} = \frac{1}{e^2}")], 46, 0.45)
        for row in back:
            row[0][:3].set_color(ACCENT)  # ln x
        keep = Text("−2 er lov: det er ln x som er negativ, ikke x", font_size=24, color=MUTED)
        left = VGroup(u_vals, back, keep).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        check_head = Text("Kontroll", font_size=28, color=MUTED)
        checks = VGroup(
            MathTex(r"u = 3:", r"\quad 3^2 - 3 = 6", font_size=38),
            MathTex(r"u = -2:", r"\quad (-2)^2 - (-2) = 4 + 2 = 6", font_size=38),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        right = VGroup(check_head, checks).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        top = VGroup(left, right).arrange(RIGHT, buff=1.0, aligned_edge=UP)
        fit(top, config.frame_width - 1.2).next_to(UP * 2.6, DOWN, 0).set_x(0)
        answer = MathTex(r"x = e^3 \ \text{ eller }\ x = \frac{1}{e^2}", font_size=54)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.2, corner_radius=0.08)
        VGroup(answer_box, answer).next_to(top, DOWN, 0.8)
        with self.voiceover(
            f"{mark('back')}Gå tilbake til x. l-n av x lik tre gir x lik e i tredje. "
            f"{mark('neg')}l-n av x lik minus to gir x lik e opphøyd i minus to, altså én delt på e i andre. "
            f"{mark('keep')}Her skal du ikke forkaste minus to. Det er l-n av x som er negativ, og x selv er positiv. "
            f"{mark('chk')}Sjekk i likningen for u: tre i andre minus tre er seks, og minus to i andre minus "
            f"minus to er fire pluss to, også seks. {mark('ans')}Svaret er x lik e i tredje, eller x lik én delt "
            "på e i andre."
        ):
            self.play(FadeIn(u_vals))
            self.wait_until_bookmark("back")
            self.play(Write(back[0]), run_time=1.4)
            self.wait_until_bookmark("neg")
            self.play(Write(back[1]), run_time=1.6)
            self.wait_until_bookmark("keep")
            self.play(FadeIn(keep))
            self.wait_until_bookmark("chk")
            self.play(FadeIn(check_head), Write(checks), run_time=2.2)
            self.wait_until_bookmark("ans")
            self.play(Write(answer), Create(answer_box))
        self.wait(0.5)
        self.clear()

    # --- 6 · oppsummering -------------------------------------------------------------------

    def summary(self):
        self.section(6)
        card_rules = fit(rules(48, 0.4), config.frame_width - 2.0)
        box = SurroundingRectangle(card_rules, color=ACCENT, buff=0.3, corner_radius=0.1,
                                   fill_color=FILL, fill_opacity=0.25)
        VGroup(box, card_rules).move_to(UP * 1.4)
        recap = VGroup(
            Text("1. Se etter samme uttrykk i andre og alene", font_size=28),
            Text("2. Sett u lik uttrykket, og løs andregradslikningen", font_size=28),
            Text("3. Sett tilbake og finn x. Forkast u ≤ 0 når u er en e-potens", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.5)
        fit(recap, config.frame_width - 1.5)
        more = fit(VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(DOWN, buff=0.12), config.frame_width - 1.0).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "Kort oppsummert: en andregradslikning i forkledning har det samme uttrykket både i andre og alene, "
            "som e opphøyd i x eller l-n av x. Sett u lik uttrykket, og løs andregradslikningen for u. Sett så "
            "tilbake, og finn x, med én likning for hver verdi av u. Er u lik e opphøyd i x, forkaster du verdier "
            f"som er null eller negative. {mark('more')}Vil du øve mer, finner du oppgaver med hint og "
            "løsningsforslag på Enkel Lærings pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(card_rules))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)

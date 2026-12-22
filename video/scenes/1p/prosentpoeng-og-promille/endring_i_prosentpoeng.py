"""Endring i prosentpoeng · Matematikk 1P · Prosent · Prosentpoeng og promille.

Content: server/knowledge_base/1p/prosent/prosentpoeng-og-promille.md, rule «Endring i prosentpoeng», with
the key points «Prosentpoeng er differansen mellom to prosenttall …», «renten går fra 4 % til 5 %» and the
two parties (10 % → 15 % and 40 % → 45 %). The rule «Endring i prosent» is shown only as the contrast.
Exam task: Eksamen 1P vår 2026 (MAT1019, LK20), del 2, oppgave 2, Utdanningsdirektoratet, PDF page 19
(bokmål). Norges Bank set the policy rate down from 4,25 % to 4 %: a) in prosentpoeng, b) in prosent.
The solutions are our own. No sympy is installed for this project, so every number was checked with exact
fractions (Python's fractions.Fraction): 5 − 4 = 1 and (5 − 4)/4 · 100 = 25; 3,2 − 3,8 = −0,6;
25 − 22 = 3, 24 − 30 = −6, 3,5 − 2,75 = 0,75; 200 000 · 0,04 = 8 000, 200 000 · 0,05 = 10 000,
10 000 − 8 000 = 2 000 and 2 000/8 000 · 100 = 25; 4 · 1,01 = 4,04; 15 − 10 = 45 − 40 = 5,
5/10 · 100 = 50 and 5/40 · 100 = 12,5; exam: 4 − 4,25 = −0,25, (4 − 4,25)/4,25 · 100 = −100/17 ≈ −5,88,
shown as ≈ −5,9; 4,25/0,25 = 17 and 4/0,25 = 16 slices, 1/17 · 100 ≈ 5,9; dividing by the new rate
gives 0,25/4 · 100 = 6,25 (wrong); check 4,25 · (1 − 1/17) = 4.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 ./render.sh scenes/1p/prosentpoeng-og-promille/endring_i_prosentpoeng.py EndringIProsentpoeng
With voice:            ./render.sh scenes/1p/prosentpoeng-og-promille/endring_i_prosentpoeng.py EndringIProsentpoeng
Final:                 ./render.sh scenes/1p/prosentpoeng-og-promille/endring_i_prosentpoeng.py EndringIProsentpoeng final
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, BG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

TITLE = "Hva er prosentpoeng? | 1P matematikk"  # the default «Hva er endring i prosentpoeng?» reads clumsily
RULE = r"p_{\text{ny}} - p_{\text{gammel}}"
TOPIC_URL = "enkellaering.no/pensum/1p/prosent/prosentpoeng-og-promille"
AGENDA = [
    "Hva er prosentpoeng?",
    "Et eksempel: ledigheten går ned",
    "Prosentpoeng eller prosent?",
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


def block(height: float, width: float, cut: bool = False) -> Rectangle:
    """One piece of a bar: grey for what stays, yellow for the change."""
    return Rectangle(
        width=width, height=height, stroke_width=3,
        stroke_color=ACCENT if cut else AXIS, fill_color=FILL if cut else LINE, fill_opacity=1,
    )


def gone(height: float, width: float) -> VMobject:
    """The dashed outline of what disappeared."""
    return DashedVMobject(Rectangle(width=width, height=height, stroke_color=AXIS, stroke_width=3), num_dashes=24)


def bar(value: float, unit: float, x: float, base_y: float, width: float) -> Rectangle:
    """A bar standing on y = base_y, value · unit tall."""
    return block(value * unit, width).move_to([x, base_y + value * unit / 2, 0])


def stack(n: int, unit: float, x: float, base_y: float, width: float, cut_top: bool = False) -> VGroup:
    """n blocks of one percentage point each, from y = base_y up; the top one yellow if cut_top."""
    return VGroup(*(
        block(unit, width, cut=cut_top and i == n - 1).move_to([x, base_y + (i + 0.5) * unit, 0]) for i in range(n)
    ))


def tag(text: str, font_size: int = 34) -> VGroup:
    """A value label on a white card, so it stays readable over lines."""
    label = Text(text, font_size=font_size)
    card = RoundedRectangle(width=label.width + 0.4, height=label.height + 0.3, corner_radius=0.1,
                            color=ACCENT, fill_color=BG, fill_opacity=1, stroke_width=3)
    return VGroup(card.move_to(label), label)


class EndringIProsentpoeng(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.example()
        self.points_or_percent()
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

    # --- intro: the rate goes from 4 % to 5 %, then the agenda ----------------------------------

    def intro(self):
        unit, base_y, w = 0.62, -2.3, 1.3
        xs = (-5.0, -3.1)
        ground = Line([xs[0] - 1.0, base_y, 0], [xs[1] + 1.0, base_y, 0], color=AXIS, stroke_width=3)
        old = stack(4, unit, xs[0], base_y, w)
        new = stack(5, unit, xs[1], base_y, w)
        tags = VGroup(tag("4 %").next_to(old, UP, 0.25), tag("5 %").next_to(new, UP, 0.25))
        names = VGroup(*(Text(t, font_size=24, color=MUTED).next_to([x, base_y, 0], DOWN, 0.2)
                         for x, t in zip(xs, ("før", "nå"))))

        title = VGroup(
            Text("Endring i", font_size=56, weight=BOLD),
            Text("prosentpoeng", font_size=68, weight=BOLD, color=ACCENT),
        ).arrange(DOWN, buff=0.2)
        sub = Text("Matematikk 1P · Prosent", font_size=26, color=MUTED)
        formula = MathTex(RULE, font_size=56)
        card = SurroundingRectangle(formula, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, formula)).arrange(DOWN, buff=0.45)
        fit(right, 5.8).move_to(RIGHT * 3.9 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(ground, old, new, tags, names, right, brand)

        level = DashedLine([xs[0] - w / 2, base_y + 4 * unit, 0], [xs[1] + w / 2, base_y + 4 * unit, 0],
                           color=AXIS, dash_length=0.12)
        top = block(unit, w, cut=True).move_to(new[4])
        brace = Brace(top, RIGHT, buff=0.15, color=AXIS)
        wrong = Text("+1 %", font_size=36, color=RED).next_to(brace, RIGHT, 0.15)
        cross = Cross(wrong, stroke_color=RED, stroke_width=5)
        right_label = VGroup(Text("+1", font_size=36, color=ACCENT), Text("prosentpoeng", font_size=26, color=ACCENT))
        right_label.arrange(DOWN, buff=0.1, aligned_edge=LEFT).next_to(brace, RIGHT, 0.15)
        with self.voiceover(
            "Renten på et lån går opp fra fire prosent til fem prosent. "
            f"{mark('how')}Hvor mye har renten økt? {mark('wrong')}Mange svarer «én prosent», men det er feil. "
            f"{mark('pp')}Renten har økt med ett prosentpoeng. {mark('v')}I denne videoen lærer du hva prosentpoeng "
            "er, og hvorfor det ikke er det samme som prosent."
        ):
            self.play(Indicate(tags[1], color=ACCENT, scale_factor=1.08), run_time=1.2)
            self.wait_until_bookmark("how")
            self.play(Create(level), FadeIn(top), run_time=1)
            self.wait_until_bookmark("wrong")
            self.play(GrowFromCenter(brace), FadeIn(wrong, shift=LEFT * 0.2))
            self.play(Create(cross))
            self.wait_until_bookmark("pp")
            self.play(FadeOut(cross), ReplacementTransform(wrong, right_label), run_time=1)
            self.wait_until_bookmark("v")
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
            f"Vi ser først {mark('r1')}hva prosentpoeng er. {mark('r2')}Så regner vi på en arbeidsledighet som går "
            f"ned, {mark('r3')}og ser på forskjellen mellom prosentpoeng og prosent. {mark('r4')}Vi tar de vanligste "
            f"feilene, {mark('r5')}løser en ekte eksamensoppgave {mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(ground, old, new, tags, names, level, top, brace, right_label, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva er prosentpoeng -----------------------------------------------------------------

    def what_it_is(self):
        self.section(1)
        unit, base_y, w = 0.75, -2.7, 1.1
        axis_x = -5.6
        axis = Line([axis_x, base_y, 0], [axis_x, base_y + 6.4 * unit, 0], color=AXIS, stroke_width=3)
        ticks = VGroup(*(Line(LEFT * 0.1, RIGHT * 0.1, color=AXIS, stroke_width=3)
                         .move_to([axis_x, base_y + i * unit, 0]) for i in range(7)))
        nums = VGroup(*(Text(f"{i} %", font_size=22, color=MUTED).next_to(t, LEFT, 0.15) for i, t in enumerate(ticks)))
        xs = (-4.2, -2.7)
        ground = Line([axis_x, base_y, 0], [xs[1] + 1.0, base_y, 0], color=AXIS, stroke_width=3)
        old = stack(4, unit, xs[0], base_y, w)
        new = stack(5, unit, xs[1], base_y, w, cut_top=True)
        names = VGroup(*(Text(t, font_size=24, color=MUTED).next_to([x, base_y, 0], DOWN, 0.2)
                         for x, t in zip(xs, ("før", "nå"))))
        level = DashedLine([axis_x, base_y + 4 * unit, 0], [xs[1] + w / 2, base_y + 4 * unit, 0],
                           color=AXIS, dash_length=0.12)
        step = Line([axis_x, base_y + 4 * unit, 0], [axis_x, base_y + 5 * unit, 0], color=ACCENT, stroke_width=10)

        calc = MathTex(r"5 - 4 = 1", font_size=72).move_to(RIGHT * 2.8 + UP * 1.4)
        what = Text("1 prosentpoeng", font_size=44, color=ACCENT).next_to(calc, DOWN, 0.5)
        not_pct = Text("ikke 1 %", font_size=30, color=MUTED).next_to(what, DOWN, 0.3)
        means = Text("ett trinn på prosentskalaen", font_size=30, color=MUTED).next_to(not_pct, DOWN, 0.5)
        with self.voiceover(
            "Mange tall i hverdagen er selv prosenter: renter, valgresultater og skattesatser. "
            f"{mark('scale')}Se for deg en skala i prosent. {mark('old')}En rente på fire prosent står her, "
            f"{mark('new')}og en rente på fem prosent står ett trinn høyere. {mark('diff')}Forskjellen er fem minus "
            f"fire, altså én. {mark('name')}Men én hva? Ikke én prosent, men ett prosentpoeng. {mark('step')}Ett "
            "prosentpoeng er ett trinn på prosentskalaen."
        ):
            self.play(Create(axis), Create(ticks), FadeIn(nums), Create(ground), run_time=1.2)
            self.wait_until_bookmark("scale")
            self.play(Indicate(nums, color=ACCENT, scale_factor=1.15), run_time=1.2)
            self.wait_until_bookmark("old")
            self.play(LaggedStart(*(GrowFromEdge(b, DOWN) for b in old), lag_ratio=0.3), FadeIn(names[0]), run_time=1.2)
            self.wait_until_bookmark("new")
            self.play(LaggedStart(*(GrowFromEdge(b, DOWN) for b in new), lag_ratio=0.3), FadeIn(names[1]), run_time=1.2)
            self.play(Create(level), run_time=0.6)
            self.wait_until_bookmark("diff")
            self.play(Write(calc), run_time=1.2)
            self.wait_until_bookmark("name")
            self.play(FadeIn(what, shift=UP * 0.15), FadeIn(not_pct))
            self.wait_until_bookmark("step")
            self.play(Create(step), FadeIn(means), run_time=1)
        self.clear()

        self.heading(1)
        top = Text("Endring i prosentpoeng", font_size=32, color=MUTED)
        f = MathTex(r"p_{\text{ny}}", "-", r"p_{\text{gammel}}", font_size=100)
        VGroup(top, f).arrange(DOWN, buff=0.45).shift(UP * 1.4)
        new_label = Text("den nye satsen", font_size=26, color=ACCENT).next_to(f[0], DOWN, 0.35)
        old_label = Text("den gamle satsen", font_size=26, color=ACCENT).next_to(f[2], DOWN, 0.35)
        signs = VGroup(
            Text("Positivt svar: satsen har gått opp", font_size=30),
            Text("Negativt svar: satsen har gått ned", font_size=30),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(DOWN * 1.35)
        uses = Text("renter  ·  valgresultater  ·  skattesatser  ·  arbeidsledighet", font_size=26, color=MUTED)
        uses.next_to(signs, DOWN, 0.6)
        with self.voiceover(
            f"Som formel: {mark('f')}endringen i prosentpoeng er p ny minus p gammel. {mark('new')}p ny er den nye "
            f"prosentsatsen, {mark('old')}og p gammel er den gamle. Du trekker altså den gamle fra den nye. "
            f"{mark('sign')}Blir svaret positivt, har satsen gått opp. Blir det negativt, har den gått ned. "
            f"{mark('use')}Prosentpoeng bruker du om tall som selv er prosenter, som renter, valgresultater, "
            "skattesatser og arbeidsledighet."
        ):
            self.play(FadeIn(top))
            self.wait_until_bookmark("f")
            self.play(Write(f), run_time=1.6)
            self.wait_until_bookmark("new")
            self.play(f[0].animate.set_color(ACCENT), FadeIn(new_label, shift=UP * 0.15), run_time=0.6)
            self.wait_until_bookmark("old")
            self.play(f[2].animate.set_color(ACCENT), FadeIn(old_label, shift=UP * 0.15), run_time=0.6)
            self.wait_until_bookmark("sign")
            self.play(LaggedStart(*(FadeIn(s, shift=RIGHT * 0.2) for s in signs), lag_ratio=0.6), run_time=1.6)
            self.wait_until_bookmark("use")
            self.play(FadeIn(uses))
        self.clear()

    # --- 2 · eksempel: ledigheten går ned ------------------------------------------------------

    def example(self):
        self.section(2)
        task = VGroup(
            Text("Arbeidsledigheten i en kommune går fra 3,8 % til 3,2 %.", font_size=32),
            Text("Hvor mange prosentpoeng har ledigheten endret seg?", font_size=32),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(UP, buff=1.3).to_edge(LEFT, buff=0.8)
        steps = VGroup(
            MathTex(r"p_{\text{ny}} - p_{\text{gammel}}", r"= 3{,}2 - 3{,}8", r"= -0{,}6", font_size=50),
            Text("Negativt svar: ledigheten har gått ned", font_size=30),
            Text("Ledigheten har gått ned med 0,6 prosentpoeng.", font_size=30),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.55).next_to(task, DOWN, 0.8).align_to(task, LEFT)
        answer_box = SurroundingRectangle(steps[2], color=ACCENT, buff=0.2, corner_radius=0.08)

        unit, base_y, w = 0.8, -3.0, 1.1
        xs = (3.6, 5.1)
        ground = Line([xs[0] - 0.9, base_y, 0], [xs[1] + 0.9, base_y, 0], color=AXIS, stroke_width=3)
        old = bar(3.8, unit, xs[0], base_y, w)
        new = bar(3.2, unit, xs[1], base_y, w)
        lost = gone(0.6 * unit, w).next_to(new, UP, 0)
        level = DashedLine(old.get_corner(UR), lost.get_corner(UR), color=AXIS, dash_length=0.1)
        tags = VGroup(Text("3,8 %", font_size=28).next_to(old, UP, 0.15), Text("3,2 %", font_size=28).move_to(new))
        names = VGroup(*(Text(t, font_size=24, color=MUTED).next_to([x, base_y, 0], DOWN, 0.2)
                         for x, t in zip(xs, ("før", "nå"))))
        minus = Text("−0,6", font_size=28, color=ACCENT).next_to(lost, UP, 0.12)
        with self.voiceover(
            "Nå et eksempel. Arbeidsledigheten i en kommune går fra tre komma åtte prosent til tre komma to prosent. "
            f"Hvor mange prosentpoeng har den endret seg? {mark('bars')}Den nye søylen er litt lavere enn den gamle. "
            f"{mark('sub')}Vi trekker den gamle fra den nye: tre komma to minus tre komma åtte. {mark('neg')}Det blir "
            f"minus null komma seks. {mark('sign')}Svaret er negativt, så ledigheten har gått ned. {mark('ans')}Den "
            "har gått ned med null komma seks prosentpoeng. Legg merke til ordet: prosentpoeng, ikke prosent."
        ):
            self.play(FadeIn(task), run_time=1)
            self.wait_until_bookmark("bars")
            self.play(Create(ground), GrowFromEdge(old, DOWN), GrowFromEdge(new, DOWN), FadeIn(tags, names),
                      run_time=1.2)
            self.play(Create(lost), Create(level), FadeIn(minus), run_time=0.8)
            self.wait_until_bookmark("sub")
            self.play(Write(steps[0][:2]), run_time=1.6)
            self.wait_until_bookmark("neg")
            self.play(Write(steps[0][2]), run_time=0.8)
            self.wait_until_bookmark("sign")
            self.play(FadeIn(steps[1], shift=RIGHT * 0.2))
            self.wait_until_bookmark("ans")
            self.play(Write(steps[2]), run_time=1.4)
            self.play(Create(answer_box))
        self.clear()

        self.heading(2)
        data = (
            ("Skattesatsen: 22 % → 25 %", r"25 - 22 = 3", "opp 3 prosentpoeng"),
            ("Et parti: 30 % → 24 %", r"24 - 30 = -6", "ned 6 prosentpoeng"),
            ("Renten: 2,75 % → 3,5 %", r"3{,}5 - 2{,}75 = 0{,}75", "opp 0,75 prosentpoeng"),
        )
        cells = [(Text(w, font_size=28), MathTex(c, font_size=40), Text(r, font_size=28, color=ACCENT))
                 for w, c, r in data]
        lefts = [0.0]  # each column starts 0.5 after the widest cell of the column before
        for col in range(2):
            lefts.append(lefts[-1] + max(row[col].width for row in cells) + 0.5)
        rows = VGroup(*(
            VGroup(*(cell.move_to([x, 1.4 - 1.35 * i, 0], aligned_edge=LEFT) for cell, x in zip(row, lefts)))
            for i, row in enumerate(cells)
        ))
        fit(rows, config.frame_width - 1.4).set_x(0)
        tip = Text("Alltid: ny minus gammel", font_size=30, color=MUTED).move_to(DOWN * 2.8)
        with self.voiceover(
            f"La oss øve litt. {mark('r1')}Skattesatsen går fra tjueto til tjuefem prosent. Tjuefem minus tjueto er "
            f"tre, så den går opp tre prosentpoeng. {mark('r2')}Et parti går fra tretti til tjuefire prosent. "
            f"Tjuefire minus tretti er minus seks, altså ned seks prosentpoeng. {mark('r3')}Renten går fra to komma "
            "sju fem til tre komma fem prosent. Tre komma fem minus to komma sju fem er null komma sju fem, så den går "
            f"opp null komma sju fem prosentpoeng. {mark('tip')}Trekk alltid den gamle fra den nye, så forteller "
            "fortegnet om det gikk opp eller ned."
        ):
            for key, row in zip(("r1", "r2", "r3"), rows):
                self.wait_until_bookmark(key)
                self.play(FadeIn(row[0], shift=RIGHT * 0.15), run_time=0.5)
                self.play(Write(row[1]), run_time=1)
                self.play(FadeIn(row[2], shift=LEFT * 0.15), run_time=0.5)
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

    # --- 3 · prosentpoeng eller prosent --------------------------------------------------------

    def points_or_percent(self):
        self.section(3)
        unit, base_y, w = 0.7, -2.6, 1.3
        xs = (-5.0, -3.2)
        ground = Line([xs[0] - 1.0, base_y, 0], [xs[1] + 1.0, base_y, 0], color=AXIS, stroke_width=3)
        old = stack(4, unit, xs[0], base_y, w)
        new = stack(5, unit, xs[1], base_y, w, cut_top=True)
        nums = VGroup(*(Text(str(i + 1), font_size=26, color=MUTED).move_to(b) for i, b in enumerate(old)))
        plus = Text("+1", font_size=28).move_to(new[4])
        tags = VGroup(tag("4 %", 30).next_to(old, UP, 0.25), tag("5 %", 30).next_to(new, UP, 0.25))
        names = VGroup(*(Text(t, font_size=24, color=MUTED).next_to([x, base_y, 0], DOWN, 0.2)
                         for x, t in zip(xs, ("før", "nå"))))

        question = VGroup(Text("Hvor stor er endringen", font_size=30, color=MUTED),
                          Text("sammenlignet med det vi hadde?", font_size=30, color=MUTED))
        question.arrange(DOWN, aligned_edge=LEFT)
        pp = VGroup(MathTex(r"5 - 4 = 1", font_size=52), Text("1 prosentpoeng", font_size=30, color=ACCENT))
        pp.arrange(RIGHT, buff=0.5)
        part = Text("Den nye blokken er 1 av 4", font_size=30)
        frac = MathTex(r"\frac{5 - 4}{4} \cdot 100", r"= \frac{1}{4} \cdot 100", r"= 25", font_size=52)
        pct = Text("25 % økning", font_size=30, color=ACCENT)
        base = Text("Den gamle renten er grunnlaget", font_size=26, color=MUTED)
        right = VGroup(question, pp, part, frac, pct, base).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
        right.move_to(RIGHT * 2.6 + DOWN * 0.15)
        pct.next_to(frac, DOWN, 0.3, LEFT)
        pct_box = SurroundingRectangle(VGroup(frac, pct), color=ACCENT, buff=0.2, corner_radius=0.08)
        with self.voiceover(
            f"Prosentpoeng forteller hvor mye satsen har endret seg. {mark('q')}Men du kan også spørre: hvor stor er "
            f"endringen sammenlignet med det vi hadde? {mark('old')}Den gamle renten på fire prosent er fire blokker, én for "
            f"hvert prosentpoeng. {mark('new')}Den nye renten har én blokk mer. {mark('pp')}Økningen er ett "
            f"prosentpoeng. {mark('part')}Men sammenlignet med den gamle renten er den nye blokken én av fire. Det er "
            f"en firedel, altså tjuefem prosent. {mark('calc')}Som regnestykke: endringen, fem minus fire, delt på den "
            f"gamle renten, fire, ganger hundre. Det blir tjuefem. {mark('ans')}Renten har økt med ett prosentpoeng, "
            "og det er en økning på tjuefem prosent."
        ):
            self.play(Create(ground), FadeIn(names), run_time=0.6)
            self.wait_until_bookmark("q")
            self.play(FadeIn(question, shift=UP * 0.15))
            self.wait_until_bookmark("old")
            self.play(LaggedStart(*(GrowFromEdge(b, DOWN) for b in old), lag_ratio=0.3), run_time=1.2)
            self.play(FadeIn(nums), FadeIn(tags[0]), run_time=0.6)
            self.wait_until_bookmark("new")
            self.play(LaggedStart(*(GrowFromEdge(b, DOWN) for b in new), lag_ratio=0.3), run_time=1.2)
            self.play(FadeIn(plus), FadeIn(tags[1]), run_time=0.6)
            self.wait_until_bookmark("pp")
            self.play(Write(pp), run_time=1.2)
            self.wait_until_bookmark("part")
            self.play(FadeIn(part, shift=UP * 0.15), Indicate(new[4], color=ACCENT, scale_factor=1.1))
            self.play(Indicate(old, color=ACCENT, scale_factor=1.04))
            self.wait_until_bookmark("calc")
            self.play(Write(frac[0]), run_time=1.2)
            self.play(Write(frac[1:]), FadeIn(base), run_time=1.2)
            self.wait_until_bookmark("ans")
            self.play(FadeIn(pct), Create(pct_box))

        loan = VGroup(
            Text("Lån på 200 000 kr, uten nedbetaling", font_size=28, color=MUTED),
            MathTex(r"4\,\%:\quad 200\,000 \cdot 0{,}04 = 8\,000", font_size=44),
            MathTex(r"5\,\%:\quad 200\,000 \cdot 0{,}05 = 10\,000", font_size=44),
            MathTex(r"10\,000 - 8\,000 = 2\,000", font_size=44),
            VGroup(MathTex(r"\frac{2\,000}{8\,000} \cdot 100 = 25", font_size=48),
                   Text("25 % mer i rente", font_size=30, color=ACCENT)).arrange(RIGHT, buff=0.4),
        ).arrange(DOWN, buff=0.38, aligned_edge=LEFT).move_to(RIGHT * 2.6 + UP * 0.1)
        kr = VGroup(tag("8 000 kr", 26).move_to(tags[0]), tag("10 000 kr", 26).move_to(tags[1]))
        kr_plus = Text("+2 000", font_size=22).move_to(new[4])
        loan_box = SurroundingRectangle(loan[4], color=ACCENT, buff=0.2, corner_radius=0.08)
        with self.voiceover(
            f"Hva betyr det for deg? {mark('loan')}Si at du har et lån på to hundre tusen kroner, og ser bort fra "
            f"nedbetaling. {mark('four')}Med fire prosent rente betaler du åtte tusen kroner i rente i året. "
            f"{mark('five')}Med fem prosent betaler du ti tusen. {mark('more')}Det er to tusen kroner mer. "
            f"{mark('pct')}Og to tusen av åtte tusen er tjuefem prosent. Søylene er de samme: du betaler tjuefem "
            "prosent mer i rente."
        ):
            self.play(FadeOut(VGroup(right, pct_box, nums)), run_time=0.6)
            self.wait_until_bookmark("loan")
            self.play(FadeIn(loan[0]))
            self.wait_until_bookmark("four")
            self.play(Write(loan[1]), ReplacementTransform(tags[0], kr[0]), run_time=1.4)
            self.wait_until_bookmark("five")
            self.play(Write(loan[2]), ReplacementTransform(tags[1], kr[1]), run_time=1.4)
            self.wait_until_bookmark("more")
            self.play(Write(loan[3]), ReplacementTransform(plus, kr_plus), run_time=1.2)
            self.wait_until_bookmark("pct")
            self.play(Write(loan[4]), run_time=1.4)
            self.play(Create(loan_box))
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        given = Text("Renten går fra 4 % til 5 %", font_size=30, color=MUTED).to_edge(UP, buff=1.3)
        wrong = VGroup(
            Text("«Renten har økt med 1 %»", font_size=36, color=RED),
            VGroup(MathTex(r"4 \cdot 1{,}01 = 4{,}04", font_size=46, color=RED),
                   Text("men renten ble 5 %", font_size=26, color=RED)).arrange(RIGHT, buff=0.4),
        ).arrange(DOWN, buff=0.3)
        right = VGroup(
            Text("«Renten har økt med 1 prosentpoeng»", font_size=36, color=GREEN),
            Text("eller: renten har økt med 25 %", font_size=28, color=GREEN),
        ).arrange(DOWN, buff=0.25)
        VGroup(wrong, right).arrange(DOWN, buff=0.8).next_to(given, DOWN, 0.6)
        tip = Text("Ledigheten: ned 0,6 prosentpoeng, ikke ned 0,6 %", font_size=28, color=MUTED)
        tip.next_to(right, DOWN, 0.7)
        with self.voiceover(
            f"Den vanligste feilen er å skrive prosent når du mener prosentpoeng. {mark('wrong')}«Renten har økt med "
            f"én prosent» betyr at renten har blitt én prosent større enn den var. {mark('calc')}Da skulle den nye "
            "renten vært fire ganger én komma null én, altså fire komma null fire prosent. Det er jo ikke fem. "
            f"{mark('right')}Riktig er: renten har økt med ett prosentpoeng. Vil du bruke prosent, er økningen "
            f"tjuefem prosent. {mark('tip')}Det samme gjelder ledigheten fra eksemplet. Den gikk ned null komma seks "
            "prosentpoeng, ikke null komma seks prosent."
        ):
            self.play(FadeIn(given))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong[0]), run_time=1.2)
            self.wait_until_bookmark("calc")
            self.play(Write(wrong[1]), run_time=1.4)
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right[0]), run_time=1.4)
            self.play(FadeIn(right[1]), Create(SurroundingRectangle(right, color=GREEN, buff=0.2)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

        self.heading(4)
        claim = Text("Like mange prosentpoeng gir lik prosentvis endring?", font_size=30, color=RED).move_to(UP * 2.45)
        unit, base_y, w = 0.05, -0.65, 0.95
        groups = []
        for cx, (a, b), name in ((-3.6, (10, 15), "Parti A"), (3.0, (40, 45), "Parti B")):
            xs = (cx - 0.65, cx + 0.65)
            ground = Line([xs[0] - 0.8, base_y, 0], [xs[1] + 0.8, base_y, 0], color=AXIS, stroke_width=3)
            old = bar(a, unit, xs[0], base_y, w)
            low = bar(a, unit, xs[1], base_y, w)
            gain = block((b - a) * unit, w, cut=True).next_to(low, UP, 0)
            labels = VGroup(Text(f"{a} %", font_size=24).next_to(old, UP, 0.12),
                            Text(f"{b} %", font_size=24).next_to(gain, UP, 0.12))
            title = Text(name, font_size=28).next_to([cx, base_y, 0], DOWN, 0.25)
            groups.append(VGroup(ground, old, low, gain, labels, title))
        pps = VGroup(*(Text("+5 prosentpoeng", font_size=28, color=ACCENT).next_to(g[5], DOWN, 0.3) for g in groups))
        calcs = VGroup(
            MathTex(r"\frac{5}{10} \cdot 100 = 50", font_size=44).next_to(pps[0], DOWN, 0.45),
            MathTex(r"\frac{5}{40} \cdot 100 = 12{,}5", font_size=44).next_to(pps[1], DOWN, 0.45),
        )
        results = VGroup(*(Text(t, font_size=28, color=GREEN).next_to(c, DOWN, 0.2) for c, t in
                           zip(calcs, ("50 % framgang", "12,5 % framgang"))))
        with self.voiceover(
            "Den andre feilen er å tro at like mange prosentpoeng gir like stor prosentvis endring. "
            f"{mark('a')}Parti A går fra ti til femten prosent. {mark('b')}Parti B går fra førti til førtifem "
            f"prosent. {mark('pp')}Begge har økt med fem prosentpoeng. {mark('wrong')}Men framgangen er ikke like "
            f"stor. {mark('ca')}For parti A er fem poeng halvparten av de ti det hadde. Fem delt på ti, ganger "
            f"hundre, er femti prosent. {mark('cb')}For parti B er fem poeng bare en liten del av førti. Fem delt på "
            f"førti, ganger hundre, er tolv komma fem prosent. {mark('tip')}Samme antall prosentpoeng, men ulik "
            "prosentvis endring, fordi partiene startet på ulikt nivå."
        ):
            self.play(FadeIn(claim, shift=DOWN * 0.15))
            for key, g in zip(("a", "b"), groups):
                self.wait_until_bookmark(key)
                self.play(Create(g[0]), GrowFromEdge(g[1], DOWN), GrowFromEdge(g[2], DOWN), FadeIn(g[5]), run_time=1)
                self.play(GrowFromEdge(g[3], DOWN), FadeIn(g[4]), run_time=0.8)
            self.wait_until_bookmark("pp")
            self.play(FadeIn(pps, shift=UP * 0.15))
            self.wait_until_bookmark("wrong")
            self.play(Create(Cross(claim, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("ca")
            self.play(Write(calcs[0]), run_time=1.2)
            self.play(FadeIn(results[0]))
            self.wait_until_bookmark("cb")
            self.play(Write(calcs[1]), run_time=1.2)
            self.play(FadeIn(results[1]))
            self.wait_until_bookmark("tip")
            self.play(*(Indicate(g[1], color=ACCENT, scale_factor=1.1) for g in groups), run_time=1.2)
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen 1P vår 2026 · Del 2 · Oppgave 2", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        task = VGroup(
            Text("I september 2025 satte Norges Bank ned styringsrenten fra 4,25 % til 4 %.", font_size=32),
            Text("a)  Hvor mange prosentpoeng ble styringsrenten satt ned med?", font_size=32),
            Text("b)  Hvor mange prosent ble styringsrenten satt ned med?", font_size=32),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        task[1:].shift(DOWN * 0.3)
        fit(task, config.frame_width - 2.4)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.5)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra 1P våren 2026. Den er fra del 2, der du har hjelpemidler. "
            f"{mark('task')}I september totusen og tjuefem satte Norges Bank ned styringsrenten fra fire komma to fem "
            "prosent til fire prosent. a: Hvor mange prosentpoeng ble styringsrenten satt ned med? b: Hvor mange "
            f"prosent ble styringsrenten satt ned med? {mark('pause')}Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=3)
        self.wait(1)
        self.clear()

        self.heading(5)
        unit, base_y, w = 0.75, -3.0, 1.2
        xs = (-4.1, -2.4)
        piece = 0.25 * unit
        ground = Line([xs[0] - 1.1, base_y, 0], [xs[1] + 0.9, base_y, 0], color=AXIS, stroke_width=3)
        old = bar(4, unit, xs[0], base_y, w)
        old_top = block(piece, w, cut=True).next_to(old, UP, 0)
        new = bar(4, unit, xs[1], base_y, w)
        lost = gone(piece, w).next_to(new, UP, 0)
        tags = VGroup(Text("4,25 %", font_size=26).next_to(old_top, UP, 0.15), Text("4 %", font_size=26).move_to(new))
        names = VGroup(*(Text(t, font_size=24, color=MUTED).next_to([x, base_y, 0], DOWN, 0.2)
                         for x, t in zip(xs, ("før", "etter"))))
        minus = Text("−0,25", font_size=24, color=ACCENT).next_to(lost, RIGHT, 0.12)

        a = VGroup(
            VGroup(Text("a)", font_size=32, color=ACCENT), MathTex(r"4 - 4{,}25 = -0{,}25", font_size=48)).arrange(
                RIGHT, buff=0.35
            ),
            Text("Satt ned med 0,25 prosentpoeng", font_size=30),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        b = VGroup(
            VGroup(Text("b)", font_size=32, color=ACCENT),
                   MathTex(r"\frac{4 - 4{,}25}{4{,}25} \cdot 100", r"= \frac{-0{,}25}{4{,}25} \cdot 100",
                           r"\approx -5{,}9", font_size=46)).arrange(RIGHT, buff=0.35),
            Text("Satt ned med omtrent 5,9 %", font_size=30),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        VGroup(a, b).arrange(DOWN, buff=0.75, aligned_edge=LEFT)
        fit(VGroup(a, b), 6.6).next_to([-0.5, 2.7, 0], DOWN, 0, LEFT)
        a_box = SurroundingRectangle(a[1], color=ACCENT, buff=0.15, corner_radius=0.08)
        b_box = SurroundingRectangle(b[1], color=ACCENT, buff=0.15, corner_radius=0.08)
        with self.voiceover(
            f"{mark('bars')}Her er de to rentene som søyler. {mark('a')}I a trekker vi den gamle renten fra den nye: "
            f"fire minus fire komma to fem er minus null komma to fem. {mark('ans')}Svaret er negativt, så renten "
            "gikk ned. Styringsrenten ble satt ned med null komma to fem prosentpoeng."
        ):
            self.wait_until_bookmark("bars")
            self.play(Create(ground), GrowFromEdge(VGroup(old, old_top), DOWN), GrowFromEdge(new, DOWN),
                      FadeIn(tags, names), run_time=1.2)
            self.play(Create(lost), FadeIn(minus), run_time=0.8)
            self.wait_until_bookmark("a")
            self.play(Write(a[0]), run_time=1.6)
            self.wait_until_bookmark("ans")
            self.play(FadeIn(a[1], shift=UP * 0.15), Create(a_box))

        cuts_old = VGroup(*(Line([xs[0] - w / 2, base_y + k * piece, 0], [xs[0] + w / 2, base_y + k * piece, 0],
                                 color=AXIS, stroke_width=1.5) for k in range(1, 16)))
        cuts_new = VGroup(*(Line([xs[1] - w / 2, base_y + k * piece, 0], [xs[1] + w / 2, base_y + k * piece, 0],
                                 color=AXIS, stroke_width=1.5) for k in range(1, 16)))
        brace = Brace(VGroup(old, old_top), LEFT, buff=0.12, color=AXIS)
        count = VGroup(Text("17 biter", font_size=22), Text("på 0,25", font_size=22, color=MUTED))
        count.arrange(DOWN, buff=0.08).next_to(brace, LEFT, 0.1)
        one = Text("1 av 17", font_size=24, color=ACCENT).next_to(lost, UP, 0.15)
        with self.voiceover(
            f"{mark('b')}I b ser vi nedgangen i forhold til den gamle renten. Den gamle renten, fire komma to fem, er "
            f"grunnlaget. {mark('frac')}Vi tar endringen, minus null komma to fem, deler på fire komma to fem og "
            f"ganger med hundre. {mark('res')}Med kalkulator blir det omtrent minus fem komma ni. {mark('ans')}Renten "
            f"ble satt ned med omtrent fem komma ni prosent. {mark('slices')}Du kan se det på søylen. Fire komma to "
            f"fem er sytten biter på null komma to fem. {mark('one')}Renten mistet én av de sytten bitene, og en "
            "syttendedel er omtrent fem komma ni prosent."
        ):
            self.wait_until_bookmark("b")
            self.play(FadeIn(b[0][0]), Indicate(tags[0], color=ACCENT, scale_factor=1.1))
            self.wait_until_bookmark("frac")
            self.play(Write(b[0][1][0]), run_time=1.4)
            self.play(Write(b[0][1][1]), run_time=1.2)
            self.wait_until_bookmark("res")
            self.play(Write(b[0][1][2]), run_time=0.8)
            self.wait_until_bookmark("ans")
            self.play(FadeIn(b[1], shift=UP * 0.15), Create(b_box))
            self.wait_until_bookmark("slices")
            self.play(Create(cuts_old), Create(cuts_new), GrowFromCenter(brace), FadeIn(count), run_time=1.4)
            self.wait_until_bookmark("one")
            self.play(Indicate(old_top, color=ACCENT, scale_factor=1.15), FadeIn(one, shift=DOWN * 0.1), run_time=1.2)

        wrong = VGroup(
            MathTex(r"\frac{-0{,}25}{4} \cdot 100 = -6{,}25", font_size=40, color=RED),
            Text("delt på den nye renten", font_size=26, color=RED),
        ).arrange(RIGHT, buff=0.35)
        fit(wrong, 6.6).next_to(b, DOWN, 0.6).align_to(b, LEFT)
        with self.voiceover(
            f"{mark('wrong')}Pass på at du deler på den gamle renten. Deler du på den nye, fire, får du minus seks "
            "komma to fem, og det er feil. Det er den gamle renten som er grunnlaget."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong), run_time=1.4)
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        f = MathTex(r"\text{endring i prosentpoeng} = " + RULE, font_size=60).shift(UP * 1.5)
        box = SurroundingRectangle(f, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Prosentpoeng: trekk den gamle satsen fra den nye", font_size=28),
            Text("2. Negativt svar betyr at satsen har gått ned", font_size=28),
            Text("3. Prosent: del endringen på den gamle satsen og gang med 100", font_size=28),
            Text("4. Fra 4 % til 5 %: 1 prosentpoeng, men 25 % økning", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(box, DOWN, 0.55)
        fit(recap, config.frame_width - 1.5)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        fit(more, config.frame_width - 1)
        with self.voiceover(
            "Kort oppsummert: endringen i prosentpoeng er den nye prosentsatsen minus den gamle. Er svaret negativt, "
            "har satsen gått ned. Vil du ha endringen i prosent, deler du endringen på den gamle satsen og ganger med "
            "hundre. Går renten fra fire til fem prosent, er det ett prosentpoeng, men en økning på tjuefem prosent. "
            f"Bruk riktig ord i svaret. {mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag "
            "på Enkel Lærings pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(f))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)

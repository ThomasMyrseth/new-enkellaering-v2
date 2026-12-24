# Auto-graded math exercises on the web: formats, tools, AI generation and verification (as of December 2026)

Scope: technical survey for Enkel Læring (Next.js 16 + shadcn/ui + KaTeX, Python backend on Cloud Run, Supabase Postgres, Claude-based assistant, 980 Markdown/LaTeX rules). Students: Norwegian, 7. trinn to R2.

Research date: 2026-12-23. Sources are docs and repos read online. No package was installed. Where a claim rests on a search-engine summary rather than a page I read directly, it is marked "(search summary)".

---

## 1. Answer types used by mature systems, and how each is checked

### Takeaway
Mature systems split answer checking into three independent axes: **value** (is it mathematically equal?), **form** (is it factored, reduced, exact, to n significant figures?) and **type** (equation vs expression vs set vs interval). STACK (Maxima) makes this most explicit, with ~40 named answer tests. Numbas and WeBWorK use **numeric sampling** for expression equivalence plus a separate pattern/form check. Khan's Perseus (MIT) is the most reusable open widget catalogue for a JS stack. GeoGebra needs a paid commercial licence.

### Cited Findings

**STACK (Moodle/ILIAS, Maxima CAS)**
- STACK answer-test families: Equivalence (AlgEquiv, AlgEquivNouns, SubstEquiv, CasEqual, SameType, SysEquiv); Syntactic form (FacForm, PartFrac, SingleFrac, CompSquare, Expanded, LowestTerms); Rule-based (EqualComAss, EqualComAssRules); Numerical (NumRelative, NumAbsolute, NumSigFigs, NumDecPlaces, NumDecPlacesWrong, SigFigsStrict, GT, GTE); Units (Units, UnitsStrict, UnitsRelative, UnitsStrictRelative, UnitsAbsolute, UnitsStrictAbsolute); Calculus (Diff, Int, Antidiff, AddConst); String (String, StringSloppy, Levenshtein, SRegExp); Other (Sets, Equiv, EquivFirst for line-by-line equivalence reasoning, PropLogic) — [STACK docs: Answer tests](https://docs.stack-assessment.org/en/Authoring/Answer_Tests/)
- Form tests such as FacForm see the student's answer as typed, because most tests run with simplification off. Simplifying the input before a form test can undo the form check — [STACK docs: Answer tests](https://docs.stack-assessment.org/en/Authoring/Answer_Tests/)
- NumDecPlaces needs the raw input name, because manipulating the input can drop trailing zeros and break the decimal-place count — [STACK docs: Answer tests](https://docs.stack-assessment.org/en/Authoring/Answer_Tests/)
- AlgEquiv checks whether `simplify(ex1-ex2) = 0`. Equations count as equivalent when they have the same roots with the same multiplicity. Inequalities are converted to the sets of reals they represent. Sets are compared element by element with algebraic equivalence. Differing sizes give `ATSet_wrongsz` — [STACK docs: Equivalence tests](https://docs.stack-assessment.org/en/Authoring/Answer_Tests/Equivalence/)
- STACK says do **not** use algebraic equivalence for floats (example `ATAlgEquiv(452,4.52*10^2)`). It lists blow-ups from expansion (`expand((x-a)^100-...)`), factoring (`factor(x^105-1)`) and trigexpand. It also names true equivalences Maxima cannot establish (Cardano's example) — [STACK docs: Equivalence tests](https://docs.stack-assessment.org/en/Authoring/Answer_Tests/Equivalence/)
- CasEqual compares parse trees with `simp:false`, so it "relies on the internal representation of expressions by Maxima". SubstEquiv searches variable substitutions. It is factorial in the number of variables, so only practical for 4 or fewer — [STACK docs: Equivalence tests](https://docs.stack-assessment.org/en/Authoring/Answer_Tests/Equivalence/)
- STACK source is GPL v3 and its docs are CC BY-SA 4.0. The current version shown is 4.15.0. "STACK has an API for stand-alone integration into other 3rd party systems." It works in Moodle and ILIAS — [GitHub maths/moodle-qtype_stack](https://github.com/maths/moodle-qtype_stack)

**Numbas (Apache-2.0, browser-based)**
- Part types: Mathematical expression, Number entry, Matrix entry, Match text pattern, Choose one / Choose several / Match choices, Gap-fill, Information only, Extension, and user-defined Custom part types — [Numbas docs: part reference](https://docs.numbas.org.uk/en/latest/question/parts/reference.html)
- Expression marking: Numbas picks random values for the free variables and evaluates both answers. The answer is correct if they agree on enough points. Settings: `checkingType` (absdiff / reldiff / dp / sigfig), `checkingAccuracy`, `vsetRangePoints` (points to check), `failureRate`, `vsetRangeStart/End`, and per-variable `valueGenerators` — [Numbas docs: mathematical expression](https://docs.numbas.org.uk/en/latest/question/parts/mathematical-expression.html)
- Because evaluation cannot check form, Numbas recommends a **pattern restriction** (`mustMatchPattern`, partial credit `mustMatchPC`, warning "after submission / while entering / prevent submission"). Equations are marked by evaluating to a boolean. Value generators must produce actual solutions about half the time, or sampling will not test anything — [Numbas docs: mathematical expression](https://docs.numbas.org.uk/en/latest/question/parts/mathematical-expression.html)
- Parsing options: "Force single letter variable names" (`xyz` becomes `x*y*z`; `pix` becomes `pi*x`). With "Allow unknown function names" off, `xsin(x)` becomes `x*sin(x)`. "Unexpected variable names" warns on `xy` when `x*y` was meant. Show preview is recommended so students see how their input was read — [Numbas docs: mathematical expression](https://docs.numbas.org.uk/en/latest/question/parts/mathematical-expression.html)
- Number entry: min/max accepted value (range), precision restriction (dp / sigfig) with optional strict trailing zeros, allow fractions, `mustBeReduced` (10/8 is marked wrong when 5/4 is the answer) — [Numbas docs: number entry](https://docs.numbas.org.uk/en/latest/question/parts/numberentry.html)
- Numbas licence is Apache-2.0. It is "a completely browser-based e-assessment/e-learning system", has a standalone Python 3 compiler, and has a `locales` directory — [GitHub numbas/Numbas](https://github.com/numbas/Numbas)

**WeBWorK / PG (MathObjects)**
- WeBWorK is listed as dual-licensed under the Artistic License and the GNU GPL — [Wikipedia: WeBWorK](https://en.wikipedia.org/wiki/WeBWorK) (secondary source; the LICENSE file in the repo was not readable via fetch: [GitHub openwebwork/pg](https://github.com/openwebwork/pg))
- Tolerance is a property of the MathObjects Context, set with `Context()->flags->set(tolerance=>..., tolType=>...)`. The tolerance interval is open: tolerance 0.5 around 42 accepts (41.5, 42.5) and rejects the endpoints — [UBC WeBWorK wiki: Numeric Tolerance](https://wiki.ubc.ca/Documentation:WeBWorK/Problem_Authoring_Templates/Numeric_Tolerance); [PG docs: Numerical Tolerance](https://openwebwork.github.io/pg-docs/sample-problems/ProblemTechniques/NumericalTolerance.html)
- Sources disagree on the default tolType. A forum post quotes absolute 0.005, and the PG sample says relative — (search summary) [PG docs](https://openwebwork.github.io/pg-docs/sample-problems/ProblemTechniques/NumericalTolerance.html), [MathObjects POD](https://webwork.maa.org/pod/pg/doc/MathObjects)

**Möbius (formerly Maple T.A., DigitalEd), commercial**
- "Maple-graded" questions exist for answers that are non-unique or need "a powerful answer-equivalence checker". They support partial credit through grading code. Student algebraic input is parsed into Maple syntax, and there are formula and Maple-syntax sub-types — [DigitalEd help: Maple-graded formula](https://www.digitaled.com/support/help/admin/Content/INST-AUTHORING/QUESTION-TYPES/MAPLE-GRADED/Author-Maple-graded-formula-question-sub-type.htm); [UWaterloo Maple TA guide](https://math.uwaterloo.ca/~pkates/mobius/short-mapleta-guide.html)

**ASSISTments**
- ASSISTments gives teachers a tool to grade open responses. Fewer than 15% of assigned open-response problems receive a teacher grade, which motivated WPI's research into automated open-response scoring with sentence embeddings — [NSF PAR: automated grading of student open responses in mathematics](https://par.nsf.gov/biblio/10156555-automated-grading-student-open-responses-mathematics)

**Khan Academy Perseus (MIT)**
- MIT licence. Exercise "editor and renderer". The project is "not accepting external contributions" and shares the code "for others to refer to and learn from". It is a monorepo that ships npm packages (`@khanacademy/perseus`) — [GitHub Khan/perseus](https://github.com/Khan/perseus)
- Widget directories include: categorizer, dropdown, expression, fill-in-the-blank, **free-response**, graded-group, graded-group-set, grapher, input-number, interactive-graph, label-image, matcher, matrix, measurer, number-line, numeric-input, orderer, plotter, python-program, radio, sorter, table, phet-simulation, iframe — [Perseus widgets folder](https://github.com/Khan/perseus/tree/main/packages/perseus/src/widgets)

**Kikora (Norwegian)**
- Kikora gives feedback on **each line** of a student's work and flags the error where it occurs, not only the final answer. Teachers see the method used. The listing claims more than 25,000 exercises for grade 5 to high school — [EduAppCenter: What is Kikora?](https://www.eduappcenter.com/apps/414) (third-party directory; no primary technical documentation found)
- STACK's `Equiv` / `EquivFirst` tests are the open-source analogue of line-by-line equivalence reasoning — [STACK docs: Answer tests](https://docs.stack-assessment.org/en/Authoring/Answer_Tests/)

**GeoGebra and Desmos (graphing / geometry)**
- GeoGebra is free only for non-commercial use. "Whether a use counts as commercial depends on the use, not the user." Online schools and publishers are listed as likely commercial users. Commercial use needs a License and Collaboration Agreement (office@geogebra.org) — [GeoGebra License](https://geogebra.org/license)
- Deep integration through the GeoGebra API is a licensed use case. Third-party question types built on the API need a separate licence — (search summary) [GeoGebra Software Licensing](https://geogebra.org/m/yumfrbjr)
- The Desmos API needs a personal API key from desmos.com/my-api, and the demo key is deprecated. API terms are at desmos.com/api-terms, which could not be retrieved — (search summary) [Desmos API](https://www.desmos.com/api); [Desmos API announce: demo key notice](https://groups.google.com/g/desmos-api-announce/c/fAvghiKr3uQ); [Desmos Studio ToS update](https://blog.desmos.com/articles/desmos-studio-terms-update/)

### Inferences
- A minimal answer-type set covers most Norwegian school tasks 7.–R2 with three checker primitives: (a) numeric with abs/rel tolerance plus an optional sig-fig/dp rule; (b) symbolic equivalence (CAS or sampling) plus an optional form predicate; (c) set/list comparison of (b) for multiple solutions. Multiple choice, matching and ordering need no CAS.
- STACK's split of "value test" vs "form test" is the key design pattern to copy. It covers tasks like «skriv på enklest mulig form», «eksakt verdi» and «faktoriser».
- STACK is GPL v3, not AGPL. Running it as a separate network service (STACK API in its own container) would likely not impose copyleft on Enkel Læring's own code. Verify this with a lawyer before relying on it.
- GeoGebra should not be embedded in a paid product without a negotiated licence. Perseus's interactive-graph or Desmos (after reading api-terms) are the alternatives for graph-drawing tasks.

### Gaps
- No primary Kikora technical documentation on how its step checker works (CAS engine, rules).
- H5P math content types and licence were not researched. No source was fetched.
- No Desmos Activity Builder grading details. The current Desmos API commercial terms page could not be retrieved.
- Möbius and ASSISTments: no full catalogue of question types was found.
- Perseus `expression` widget internals (KAS library, sampling vs symbolic) were not verified in this session.

---

## 2. Open-source libraries usable in this stack (input, parsing, equivalence, safe evaluation)

### Takeaway
**MathLive** (MIT) is the strongest browser math-input choice. It has a virtual keyboard, a built-in `decimalSeparator=","` option, a speech/ARIA layer and custom keyboard layouts. Its UI strings do not include Norwegian, but you can add them. **CortexJS Compute Engine** (MIT) parses LaTeX to MathJSON and can simplify and evaluate client-side. On the server, sympy's `parse_latex` is labelled experimental, and `parse_expr`/`sympify` call `eval`. Several 2026 CVEs show RCE in apps that passed user input to `parse_expr`, so server-side checking needs an AST allow-list, exponent caps and a process-level timeout.

### Cited Findings

**Math input in the browser**
- MathLive: MIT licence. "Mobile-ready virtual keyboards", "full virtual keyboard UI with custom layouts", "Screen-reader friendly with math-to-speech and ARIA labels", MathML import/export. Major releases come about every six months (June/January) — [GitHub arnog/mathlive](https://github.com/arnog/mathlive)
- `MathfieldElement.decimalSeparator` is `"." | ","` with default `"."`. When set to `","`, the comma key inserts the LaTeX `{,}` after digits, and the virtual keyboard's "." key is relabelled — [MathLive API](https://mathlive.io/mathfield/api/); [MathLive customizing guide](https://mathlive.io/mathfield/guides/customizing/)
- MathLive UI languages: English, Arabic, German, Greek, Spanish, Farsi, French, Italian, Japanese, Polish and Russian. Norwegian is **not** listed. `MathfieldElement.strings` can add a new locale — [MathLive customizing guide](https://mathlive.io/mathfield/guides/customizing/); [MathLive API: strings](https://mathlive.io/mathfield/api/)
- Custom virtual keyboard layouts are defined as rows of keycaps (`latex`, `class`, `width`). Rows should have at most 10 keycaps — [MathLive virtual keyboard guide](https://mathlive.io/mathfield/guides/virtual-keyboard/)
- MathQuill: MPL 2.0 (file-level copyleft: modified MathQuill files must stay open, and your own code is unaffected). Snyk rates the npm `mathquill` package "Inactive", with no npm release in 12 months. Forks exist from Khan, Desmos-supported developers, Digabi (Finnish matriculation exam) and WeBWorK — (search summary) [MathQuill LICENSE mirror](https://third-party-mirror.googlesource.com/MathQuill/+/19406a115f4a74e7f4a930216ac0184e350b200a/LICENSE.md); [Snyk: mathquill](https://snyk.io/advisor/npm-package/mathquill); [github.com/digabi/mathquill](https://github.com/digabi/mathquill)

**Parsing to a CAS**
- CortexJS Compute Engine: MIT. Parses LaTeX to MathJSON, `simplify("x + x + 1")` gives `2x + 1`, numeric `N("\\sqrt{2}")`. It ships an npm package, a CLI and an MCP server — [GitHub cortex-js/compute-engine](https://github.com/cortex-js/compute-engine)
- sympy `parse_latex(s, strict=False, backend='antlr')`: "The current implementations are experimental." ANTLR backend (ported from latex2sympy) needs `antlr4-python3-runtime==4.11`. It "may fail to fully parse an expression, yet not throw a warning": `parse_latex(r'x -')` returns `x`. The Lark backend rejects ill-formed input (`UnexpectedEOF`) but lacks matrices, higher-order/partial derivatives and multiple integrals. Lark is intended to replace ANTLR eventually — [sympy docs: parsing](https://docs.sympy.org/latest/modules/parsing.html)
- `parse_expr`: "Note that this function uses `eval`, and thus shouldn't be used on unsanitized input." `implicit_multiplication_application` must be added explicitly. `convert_xor` (`^` as power) is in the standard transformations — [sympy docs: parsing](https://docs.sympy.org/latest/modules/parsing.html)
- `sympify`: "Note that this function uses `eval`, and thus shouldn't be used on unsanitized input" — [sympy docs: core](https://docs.sympy.org/latest/modules/core.html)

**Equivalence-checking pitfalls**
- sympy recommends `simplify(a-b) == 0`. If simplify cannot show zero, `expr.equals(0)` returns False if it cannot be zero, and **None** if it cannot decide — [sympy wiki: Development Tips](https://github.com/sympy/sympy/wiki/Development-Tips); [sympy core docs: Expr.equals](https://github.com/sympy/sympy/blob/master/doc/src/modules/core.rst)
- The sympy release notes say proving equality "is in general a difficult one … there will always be an expression that will slip through the algorithm" — [sympy Release Notes 0.7.2](https://github.com/sympy/sympy/wiki/Release-Notes-for-0.7.2)
- sympy's matrix tutorial names the tradeoff: rewriting plus simplify is slow, and "random numeric testing" costs accuracy — [sympy matrices tutorial](https://github.com/sympy/sympy/blob/master/doc/src/tutorials/intro-tutorial/matrices.rst)
- STACK's AlgEquiv has the same limits (Cardano example, blow-ups). It recommends against equivalence on floats — [STACK docs: Equivalence tests](https://docs.stack-assessment.org/en/Authoring/Answer_Tests/Equivalence/)
- Numbas avoids symbolic proof and samples numerically, so it needs pattern restrictions for form — [Numbas docs: mathematical expression](https://docs.numbas.org.uk/en/latest/question/parts/mathematical-expression.html)

**Safe server-side evaluation**
- CVE-2026-55546 (qwed-mcp, rated 9.8 critical) and CVE-2026-55585 (qwed) are RCEs from passing user math input to `sympy.parse_expr()`. `parse_expr` ends in Python `eval()` with the full builtins namespace unless `global_dict` sets `{"__builtins__": {}}`. The mitigations named are a restricted `global_dict` and AST validation — [SecureLayer7: CVE-2026-55546](https://securelayer7.net/lab/cve-2026-55546-qwed-mcp-sympy-parse-expr-rce); [SecureLayer7: CVE-2026-55585](https://securelayer7.net/lab/cve-2026-55585-qwed-authenticated-rce-sympy-parse-expr)
- `parse_expr("7.14e-30370322")` was reported to hang — [Stack Overflow archive](https://kiwix.lema.org/stackoverflow.com_en_all_2023-11/questions/62483125/sympy-parse-expr-takes-a-long-time)
- asteval docs: denial of service "is hard to detect before it happens, and even challenging to detect while it is happening" — [asteval: Motivation](https://lmfit.github.io/asteval/motivation)

### Inferences
- Recommended pipeline (inference): MathLive → `getValue('latex')` or the MathJSON output → server. On the server, parse with **your own whitelist grammar**, or with Lark `parse_latex`, which rejects partial parses. Never use `sympify`/`parse_expr` on raw strings. Run each check in a subprocess or worker with a hard kill (for example 2 s) and a memory cap. Reject exponents or integers above a size limit before evaluation.
- Use a **hybrid equivalence check**: (1) cheap numeric sampling at 5–20 random points over the domain, avoiding poles; (2) if that passes, optionally `simplify(a-b)==0` or `equals`; (3) a separate form predicate. Treat `None` from `equals` as "send to review", not as wrong.
- Domain issues to encode per task, not globally: `sqrt(x^2)` vs `|x|`, `(x^2-1)/(x-1)` vs `x+1` (removable hole), `ln(x^2)` vs `2ln x`. Sample only inside the task's stated domain.
- Compute Engine (MIT, JS) could give instant client-side "is this parseable / preview" feedback, with authoritative grading still on the server.

### Gaps
- Licences of latex2sympy2, math.js and nerdamer were not verified in this session.
- Compute Engine's `isEqual`/`isSame` semantics and its reliability for equivalence were not documented on the page read.
- No benchmark was found comparing false-accept/false-reject rates of numeric sampling vs symbolic simplification on school-level answers.

---

## 3. Norwegian decimal comma and notation

### Takeaway
All three major tools support a decimal comma, each with a catch. MathLive emits `{,}` in LaTeX. Numbas's `si-fr` style matches «250 000,5» exactly. STACK's per-question "Decimal separator" option switches list and set separators to **semicolons**. Implicit multiplication, «·» and function-name splitting need explicit parser rules.

### Cited Findings
- Numbas notation styles: `plain`, `en` (1,234,567.89), `si-en` (1 234 567.890 123), **`si-fr` (1 234 567,890 123: space thousands, comma decimal)**, `eu` (1.234.567,89), `plain-eu` (1234567,89), `ch`, `in`, `scientific`. The student's answer is read with "the first allowed style for which it is a valid representation". `1.234` is 1.234 in English but 1234 in French notation — [Numbas docs: number notation](https://docs.numbas.org.uk/en/latest/number-notation.html); [Numbas docs: number entry](https://docs.numbas.org.uk/en/latest/question/parts/numberentry.html)
- STACK "Decimal separator" option (`decimals`): `.` or `,`. With a comma, "items in sets, lists, and function arguments will no longer be separated by a comma … items will be separated by a semicolon (;)". Teachers still write strict Maxima syntax with `.`. The field was added to the Moodle plugin in 2023 with default `.` — (search summary) [STACK docs: Question options](https://docs.stack-assessment.org/en/Authoring/Question_options/); [STACK docs: Entry of numbers](https://docs.stack-assessment.org/en/Developer/Syntax_numbers/); [STACK docs: Numbers](https://docs.stack-assessment.org/en/CAS/Numbers/)
- STACK's developer page discusses stricter/looser variants ("weak" modes that resolve ambiguous commas). The implemented behaviour is the strict two-choice setting — (search summary) [STACK docs: Entry of numbers](https://docs.stack-assessment.org/en/Developer/Syntax_numbers/)
- MathLive `decimalSeparator=","` inserts `{,}` in the LaTeX — [MathLive API](https://mathlive.io/mathfield/api/)
- Numbas implicit multiplication and splitting options (`xyz` → `x*y*z`; `xsin(x)` → `x*sin(x)`; `ln abs(x)` → `ln(abs(x))`) — [Numbas docs: mathematical expression](https://docs.numbas.org.uk/en/latest/question/parts/mathematical-expression.html)

### Inferences
- Normalisation rules for a Norwegian parser (inference, to be tested):
  1. LaTeX `{,}` and `,` between digits mean decimal comma.
  2. A space or thin space (`\,`, `\ `) between digit groups of 3 means a thousands separator. Strip it only when the groups are exactly 3 digits.
  3. Use `;` as the list/solution separator in UI copy («x = 2 ; x = −3»), or give each solution its own input box. The second avoids the comma ambiguity entirely.
  4. Map `\cdot`, `·`, `×` and `*` to multiplication.
  5. Map `lg` to log10 and `ln` to the natural log. Treat `log` as ambiguous: in Norwegian school practice it usually means lg.
  6. Map `sin^{-1}` to `asin` only when the task context is trigonometry.
  7. Accept `e` as Euler's number only when no variable `e` is declared.
- Prefer separate input boxes per solution and per coordinate (x, y) over one free-text list. This sidesteps the comma/list conflict that forced STACK to use semicolons.
- For GeoGebra/CAS habits: accept `sqrt(2)` typed as text, `2^(1/2)` and `√2`, and show a live KaTeX/MathLive preview so students see how input was read. Numbas recommends a preview for the same reason.

### Gaps
- No source found on how Kikora, Matematikk.org or NDLA handle «lg» vs «log» and «·» in input.
- MathLive Norwegian virtual-keyboard layouts: none found. A custom layout would have to be written.

---

## 4. Randomised parameters / task templates vs fixed tasks; storage formats and versioning

### Takeaway
STACK, Numbas and WeBWorK all treat a task as a **template**: question variables are generated per student or seed, and the answer is computed from them by the CAS. Numbas also lets authors control how *answer-checking* values are sampled. QTI 3.0 is the interchange standard, but math entry needs a Portable Custom Interaction (PCI). PCI interop is weak. A simple versioned JSON/YAML schema in Postgres is the pragmatic choice; add QTI export only if schools demand it.

### Cited Findings
- Numbas variable value generators override sampling per variable (example `random(sqrt(1-x^2), random(vRange))` to hit solutions about half the time) — [Numbas docs: mathematical expression](https://docs.numbas.org.uk/en/latest/question/parts/mathematical-expression.html)
- STACK: question-variable values are simplified if the question simplifies. Form tests need the raw input — [STACK docs: Answer tests](https://docs.stack-assessment.org/en/Authoring/Answer_Tests/)
- WeBWorK randomises in PG and sets tolerance through the MathObjects Context — [UBC WeBWorK wiki](https://wiki.ubc.ca/Documentation:WeBWorK/Problem_Authoring_Templates/Numeric_Tolerance); [Problem generation with WeBWorK (U. Lethbridge PDF)](https://www.ulethbridge.ca/sites/default/files/2017/09/problemgenerationwithwebwork.pdf)
- QTI v3 lists Custom Interaction and Portable Custom Interaction (PCI) under miscellaneous interactions — [IMS QTI v3 overview](https://www.imsglobal.org/sites/default/files/spec/qti/v3/info/index.html)
- A PCI "references all of the code that is required to run the item". It registers through an AMD module `qtiCustomInteractionContext` — [IMS PCI v1.0](https://www.imsglobal.org/sites/default/files/assessment/pciv1p0/pciv1p0.html)
- The QTI 3.0 Best Practices guide (3.0.1) warns of "interoperability issues surrounding specific file formats … or custom interaction code" — [QTI v3 Best Practices](https://www.imsglobal.org/node/196951)
- Older Oxford work did math entry in QTI with a `customInteraction` using `syntax="text/x-maxima"` — [Oxford: Maths with QTI – Response Processing](https://learntech.medsci.ox.ac.uk/wordpress-blog/?p=835)

### Inferences
- Suggested task schema (inference): `{id, rule_id, version, level, stem_md (KaTeX), params: {name: generator}, constraints: [...], parts: [{type, answer_expr, checker: {kind, tol, tol_type, sigfigs, form: [...], domain}, hints: [...]}], solution_md, source: human|ai, verified_by: {cas_hash, reviewer}}`. Store it as JSONB in Postgres, or as YAML front-matter next to the existing Markdown rules.
- Versioning: make task rows immutable. Every attempt stores `task_id + version + seed`, so any attempt can be re-rendered and re-graded after edits.
- Randomised templates pair well with AI. The LLM writes the template and generator constraints once, and the CAS solves each instance deterministically. No per-student LLM cost and no per-instance hallucination risk.
- Fixed exam tasks (rewritten eksamensoppgaver) should stay fixed. Randomise only practice tasks.

### Gaps
- No primary source was read for the STACK question export format (XML/YAML) or the STACK API endpoints. The STACK API doc URL returned 404.
- H5P content-type JSON schema and licence were not researched.
- No QTI 3.0 response-processing details for MathML-valued responses were found.

---

## 5. AI generation and verification of tasks (2024–2026)

### Takeaway
Final answers from LLM-generated math items are often right. Full items (distractors, multi-step logic, rationale) fail much more often. That makes **generate-then-verify with a CAS** plus human review the defensible pattern. LLM grading of free-text/handwritten math reaches κ ≈ 0.7–0.9 against humans in human-in-the-loop setups, but transcription and single-pass variance are the weak points. Khan's experience: tool use (calculator/symbolic) and feeding human-written solutions into the prompt improved accuracy. A 2024–2026 RCT found Khanmigo added nothing over plain Khan practice, because students stopped using it once it withheld answers.

### Cited Findings

**Generation quality**
- 75 grade 3–5 items from three *small local* models (Qwen3 8B, Gemma 3 4B, Phi-4-mini): only 37/75 (49%) had a correct key. Only 8 of those 37 had three diagnostic distractors, and only 7/75 (9%) passed all six rubric dimensions. Multi-step fraction items: 1/15 correct key. The most common failures were "no valid option" (16) and key–rationale inconsistency (14). Single coder, descriptive pilot — [Kim, AIME-Con 2026 WIP, "Building Teacher Capacity to Generate and Evaluate Math Items with Small LLMs"](https://aclanthology.org/2026.aimecon-wip.44.pdf)
- LLM math tutoring dialogues: 90% show high-quality instructional support, "however, many contain errors — only 56.6% are entirely correct" — [Beyond Final Answers: Evaluating LLMs for Math Tutoring (arXiv 2503.16460)](https://arxiv.org/html/2503.16460)
- GPT-4 generating middle-school explanations: 2 of 33 problems had math errors (about 94% correct) — (search summary) [NSF PAR: Can LLMs generate middle school mathematics explanations](https://par.nsf.gov/servlets/purl/10470445)
- LLMs detecting errors in LLM-generated primary word problems: accuracy 53.3%–90%, average 76.5% — (search summary) [Massey University report](https://mro.massey.ac.nz/server/api/core/bitstreams/8ff79c96-1ad9-40b8-9c99-3b6038a75446/content)

**Verification with code/CAS**
- "Arrows of Math Reasoning Data Synthesis" generates problems from executable programs. It keeps only items where the LLM's answer matches the interpreter's output ("bilateral verification"). A critique argues the "correctness-guaranteed" claim does not fully hold — (search summary) [Pith: arXiv 2508.18824](https://pith.science/paper/2508.18824)
- SymCode turns problems into SymPy code, executes it and refines it on error until it succeeds or hits a retry limit (Findings of EACL 2026) — (search summary) [arXiv 2510.25975](https://arxiv.org/pdf/2510.25975)
- A NeurIPS ML4PS 2025 workshop paper verifies each reasoning step with a generated SymPy script that returns a binary outcome — (search summary) [ML4PS 2025](https://ml4physicalsciences.github.io/2025/files/NeurIPS_ML4PS_2025_20.pdf)

**Grading free text / handwritten work with LLMs**
- Human-in-the-loop LLM grading of handwritten math exams: about 23% less grading time. Quadratically weighted κ was generally 0.70–0.96. Each response was graded 5 times to reduce stochasticity — [arXiv 2603.13083](https://arxiv.org/html/2603.13083)
- GPT-4 on handwritten university exams: "reliable and cost-effective for initial grading, subject to subsequent human verification". α ≥ 0.8 was the reliability threshold — [arXiv 2408.11728](https://arxiv.org/pdf/2408.11728) / [Teaching Mathematics and its Applications, DOI 10.1093/teamat/hrag010](https://doi.org/10.1093/teamat/hrag010)
- In a 2026 vision-LLM study, 87% of errors in the best model came from transcription failures, not from misapplying the rubric — (search summary) [arXiv 2605.19043](https://arxiv.org/html/2605.19043v1)
- A fine-tuned Mistral scoring middle-school open-ended math: Cohen's κ mean 0.60, range 0.38–0.89 — (search summary) [NSF PAR 10541415](https://par.nsf.gov/biblio/10541415-automated-assessment-math-education-comparative-analysis-llms-open-ended-responses)
- An earlier feature-based (non-LLM) NAEP middle-grade math scorer reached κ 0.404 — (search summary) [Springer IJAIED s40593-024-00418-w](https://link.springer.com/article/10.1007/s40593-024-00418-w)

**Hints and guardrails (Khanmigo)**
- Khan's fixes for math errors: a calculator tool; gathering human-made exercises, steps, hints and solutions *before* computing; moving from GPT-4 Turbo to GPT-4o; hidden reasoning about how the student reached their answer; symbolic capabilities; graphics converted to text descriptions; a tutoring-quality dashboard tracking math error rates. No before/after numbers given (Feb 2025) — [Khan Academy blog: Khanmigo Math Computation and Tutoring Updates](https://blog.khanacademy.org/khanmigo-math-computation-and-tutoring-updates/)
- Common Sense Media: persistent prompting often got Khanmigo to give a more complete answer than intended — (search summary) [Common Sense Media AI rating: Khanmigo](https://www.commonsensemedia.org/ai-ratings/khanmigo)
- CNN: Khanmigo rejected a correct division answer three times — (search summary) [AOL/CNN](https://www.aol.com/meet-ai-tutor-110622844.html)
- University of Toronto RCT (Oreopoulos & Low, NBER draft, Aug 2026), 18 Tennessee middle schools, 2024–2026, low-achieving students. Khan Academy helped modestly, but "the Khanmigo tutor didn't add anything". Students tried to extract answers, then mostly stopped using it when it offered questions or hints. "Seeking help with one's own confusion remained a choice, and most students declined it most of the time." — [KQED MindShift / Hechinger Report](https://www.kqed.org/mindshift/66662/students-didnt-get-answers-from-khanmigo-they-didnt-want-its-questions-either)

**Cost inputs (Claude API, Dec 2026)**
- Per MTok input/output: Opus 5.5 $4/$20; Sonnet 5.5 $2/$10; Sonnet 5 $2/$10; Haiku 5.5 $0.10/$0.50 (prompts ≤100k tokens). The Batch API is 50% off. Cache hits on Opus/Sonnet 5.5 cost 0.05× input. Claude 4.7+ tokenizer produces about 30% more tokens for the same text — [Claude API pricing](https://platform.claude.com/docs/en/about-claude/pricing)

### Inferences
- **Cost per generated task** (my arithmetic, assuming about 3,000 input tokens (rule Markdown + prompt + few-shot) and 800 output tokens):
  - Sonnet 5.5: about $0.014 per task, or about $0.007 with Batch.
  - Opus 5.5: about $0.028.
  - Haiku 5.5: about $0.0007.
  - 980 rules × 10 tasks with Sonnet 5.5 Batch ≈ $70. Add CAS verification (near-zero cost) and one LLM self-critique pass (roughly 2×).
  - Generation cost is negligible next to human review time.
- **Per-attempt AI grading/hint cost** with Haiku 5.5 (about 2k in / 300 out) ≈ $0.00035. Prompt-cache the rule text.
- Recommended pipeline (inference):
  1. The LLM outputs a structured template (params, constraints, answer as a sympy-parseable expression, solution steps).
  2. The server instantiates N seeds and solves each with sympy.
  3. Check that the LLM's answer equals the CAS answer, that the constraints hold (integer answers, no division by zero, «pene tall»), and that each solution step is equivalent (STACK-style Equiv).
  4. Reject or regenerate on mismatch.
  5. A human reviews a sample before publishing (`verified_by`).
  6. Do not let the LLM write distractors without a CAS check that each distractor ≠ key and maps to a named misconception.
- The Kim pilot used 4–8B local models, so its 49% key-accuracy is a **lower bound**, not representative of frontier Claude models. Its structural point still applies: a correct key does not mean a good item.
- Hints: generate hints at authoring time (verified, cached) rather than live. Use live Claude only for "explain my mistake", grounded with the verified solution and the CAS diff, as Khan does. Make the first hint free and visible, not opt-in: the RCT shows opt-in help goes unused.
- Free-text explanations: use LLM scoring for formative feedback only, not for grades. Score 3–5 times and route disagreement to «usikker» or teacher review.

### Gaps
- No 2025–2026 study found that measures error rates of *frontier* models (Claude/GPT-5-class) generating school math exercises against a CAS check.
- No Norwegian-language evaluation of LLM-generated math tasks found.
- The KQED article gives no effect sizes or usage percentages for the Khanmigo RCT.
- No primary Khan documentation of Khanmigo's answer-withholding guardrail design was read.

---

## 6. Progress tracking data model, spaced repetition, privacy for minors in Norway

### Takeaway
Store raw attempts as immutable events (task, version, seed, raw input, normalised answer, verdict, checker trace, time, hints used) and derive mastery per rule from them. FSRS (MIT, `pip install fsrs`) is the current open-source scheduler, with default desired retention 0.9 and benchmarks well above simple baselines. In Norway, personopplysningsloven § 5 still sets **13 years** for consent to information society services. A proposal to raise it to 15 was consulted on in 2025, and no confirmed enactment was found. Datatilsynet's 2025 supervision of 50 municipalities found weak privacy assessment of digital learning tools.

### Cited Findings

**Spaced repetition**
- py-fsrs: MIT, `pip install fsrs`. API: `Scheduler().review_card(card, rating)`, `get_card_retrievability(card)`, ratings Again=1..Easy=4, `ReviewLog`. `Optimizer(review_logs).compute_optimal_parameters()` / `compute_optimal_retention()` needs `fsrs[optimizer]`. Default `desired_retention=0.9` — [GitHub open-spaced-repetition/py-fsrs](https://github.com/open-spaced-repetition/py-fsrs)
- SRS benchmark (about 10k collections, about 350M evaluation reviews without same-day reviews; the page states dataset sizes inconsistently). Log loss / RMSE(bins) / AUC: FSRS-6 0.3460 / 0.0653 / 0.7034; FSRS-5 0.3561 / 0.0742 / 0.7010; AVG baseline 0.3945 / 0.1034 / 0.4997; neural RWKV-Instant best at 0.2773 / 0.02502 / 0.8329. SM-2 is not in the results tables — [GitHub open-spaced-repetition/srs-benchmark](https://github.com/open-spaced-repetition/srs-benchmark)
- FSRS research: ACM KDD paper ("A Stochastic Shortest Path Algorithm for Optimizing Spaced Repetition Scheduling") and IEEE TKDE paper — [FSRS wiki: ABC of FSRS](https://github.com/open-spaced-repetition/fsrs4anki/wiki/ABC-of-FSRS)

**Norwegian privacy law for minors**
- Personopplysningsloven § 5: "Aldersgrensen er 13 år for samtykke etter personvernforordningen artikkel 6 nr. 1 bokstav a … i forbindelse med formål som nevnt i personvernforordningen artikkel 8 nr. 1." No amendment note shown — [Lovdata: personopplysningsloven § 5](https://lovdata.no/lov/2018-06-15-38/§5)
- Justisdepartementet's consultation of 7 July 2025 proposed raising the limit from 13 to 15 — [Høringsnotat 7. juli 2025 (copy hosted by Værøy kommune)](https://varoy.kommune.no/_f/p1/i74ab8f21-b823-4db5-9c8f-c58832e447ad/horingsnotat-forslag-til-endringer-i-personopplysningsloven-aldersgrense-for-barns-samtykke-ved-bruk-av-informasjonssamfunnstjenester-sosiale-medier-mv.pdf). Medietilsynet and LDO supported it — [Medietilsynet høringssvar](https://www.medietilsynet.no/globalassets/dokumenter/horinger/2025-horingssvar/medietilsynets-horingssvar--endringer-i-personopplysningsloven--aldersgrense-for-barns-samtykke-ved-bruk-av-informasjonssamfunnstjenester.pdf); [LDO høringssvar](https://ldo.no/content/uploads/2025/11/Horingssvar-til-Forslag-til-endringer-i-personopplysningsloven-–-Aldersgrense-for-barns-samtykke-ved-bruk-av-informasjonssamfunnstjenester-sosiale-medier-mv.-.pdf)
- The bill received over 8,000 consultation responses and was due for Storting debate in 2026 — (search summary) [digi.no: Fem tøffe tester for personvernet i 2026](https://www.digi.no/debatt/fem-toffe-tester-for-personvernet-i-2026/3096625)
- Datatilsynet ran written supervision of 50 municipalities in 2025 on privacy in digital learning tools. "Hundreds of digital learning tools are not being assessed well enough" (Line Coll). Privacy for children and young people was a 2025 priority — (search summary) [Datatilsynet årsrapport 2025](https://www.regjeringen.no/contentassets/9c922694cba941a5884132809284fe07/2025_datatilsynets-arsrapport.pdf); [Altinget](https://www.altinget.no/artikkel/kommunene-har-ikke-kontroll-paa-digitale-verktoey-i-skolen-ber-staten-gripe-inn)
- KS's SkoleSec toolkit references Datatilsynet's guidance on data processing agreements and records of processing for schools — (search summary) [KS: SkoleSec – hva må jeg gjøre](https://www.ks.no/fagomrader/digitalisering/skolesec/hva-ma-jeg-gjore/)

### Inferences
- Minimal schema (inference):
  - `exercise_attempts(id, user_id, task_id, task_version, seed, raw_input, normalized, verdict, partial_score, checker_trace jsonb, hints_used, ms_spent, created_at)`
  - `rule_mastery(user_id, rule_id, p_mastery or fsrs_card jsonb, due_at, updated_at)`
  - `review_logs` for the FSRS optimizer
- Per the repo's CLAUDE.md, any new table read through supabase-py needs `grant ... to service_role` in the Alembic migration.
- Map exercise outcome to FSRS rating: wrong = Again; right with hints = Hard; right = Good; right fast with no hints = Easy. Schedule at the **rule** level (980 cards), not the task level, and draw a fresh randomised instance each review.
- Legal basis: Enkel Læring is a private, paid service (not a school-procured tool). For students under 13 who sign up themselves, consent must come from guardians under the current § 5. If the 15-year proposal is enacted, that covers most of 7.–10. trinn. Design guardian consent and an age gate now.
- Data minimisation: free-text explanations and «hjelp»-chat logs sent to Claude are personal data about minors. Avoid sending names. Set short retention, and check Anthropic's DPA and data residency (`inference_geo`, 1.1× price).

### Gaps
- No confirmation that the § 5 change to 15 was adopted or has an in-force date. Check stortinget.no and Lovdata.
- No specific Datatilsynet guide on edtech for children (title or URL) was retrieved.
- No source read on Bayesian Knowledge Tracing / Elo-style mastery models for comparison with FSRS.
- ts-fsrs (TypeScript) licence and version were not verified.

---

## 7. Accessibility of math input and mobile input

### Takeaway
MathLive is the only surveyed input with built-in speech, ARIA labels, MathML fallback, keyboard navigation and an automatic virtual keyboard on touch devices. Independent evidence of how it behaves with NVDA/VoiceOver was not found. MathJax history shows screen-reader math support depends heavily on browser and AT combinations, so manual testing is required. Always offer a plain-text fallback input.

### Cited Findings
- MathLive static components get auto-generated `aria-label` speakable text and a hidden MathML fallback. With `tabindex="0"` they can be tabbed to and read via Space/Enter. Role is `img` — [MathLive static rendering guide](https://mathlive.io/mathfield/guides/static/)
- Speech shortcuts: Alt/⌥+Ctrl+↑ speaks the whole formula, Alt/⌥+Ctrl+↓ speaks the selection — [MathLive speech guide](https://mathlive.io/mathfield/guides/speech/)
- `renderAccessibleContent`: `"mathml"` (default) and/or `"speakable-text"` — [MathLive API](https://mathlive.io/mathfield/api/)
- Virtual keyboard policy: `"auto"` shows on focus on touch-capable devices (phones, tablets, touch laptops); `"manual"`; `"sandboxed"` for iframes — [MathLive API](https://mathlive.io/mathfield/api/); [MathLive virtual keyboard guide](https://mathlive.io/mathfield/guides/virtual-keyboard/)
- MathJax docs: VoiceOver on macOS may not announce math in Firefox or Chrome, so Safari is recommended. Older NVDA needed MathPlayer. A MathJax v3 change that stopped hiding MathML reduced out-of-the-box AT support — (search summary) [MathJax legacy accessibility docs](https://docs.mathjax.org/en/v3.2/basic/legacy-accessibility.html); [MathJax issue #2260](https://github.com/mathjax/MathJax/issues/2260)

### Inferences
- KaTeX (already in the stack) emits MathML alongside HTML for reading. Inputs need MathLive or a text field.
- Offer a dual input mode: MathLive for rich input, plus a plain `<input inputmode="decimal">` for pure numeric answers. On iOS/Android that gives the native numeric keypad with a comma key, and it is far more robust for screen readers.
- Write a custom MathLive layout for Norwegian school needs: digits, `,`, `·`, fraction, `√`, `^`, `π`, `( )`, `=`, `<`/`≤`, `±`, `ln`/`lg`, `sin`/`cos`/`tan`, and «x»/«y». Keep rows to 10 keys or fewer per the docs. Add Norwegian UI strings through `MathfieldElement.strings`.
- Test plan: VoiceOver + Safari (iOS/macOS) and NVDA + Firefox/Chrome (Windows). The frontend-designer agent can check layout at phone/tablet widths, but AT testing needs a human.

### Gaps
- No MathLive-specific NVDA/JAWS/VoiceOver test reports were found.
- No WCAG conformance statement for MathLive was found.
- No data on how Norwegian pupils perform with virtual math keyboards vs typing on phones.

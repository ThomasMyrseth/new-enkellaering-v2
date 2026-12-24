// Run: npm test (node --test; Node 24 strips the types). Replays the prototype's tester walks on the step machine.
import { test } from "node:test";
import assert from "node:assert/strict";

import { GATE, MIXED, buildStations, createFlow, emptyState, label, lessonData, type FlowState, type ItemData, type Station } from "./kursFlow.ts";
import type { KursTask, McQuestion } from "../types/kurs.ts";

const T = "1t/kap/tema";
const mc = (id: string, rule_ids: string[]): McQuestion => ({ id, ref: `${T}/flervalg/${id}`, rule_ids, stem_md: id, options: [{ text_md: "a" }, { text_md: "b" }] });
const task = (id: string, rule_ids: string[], parts = ["a)"], self = false): KursTask => ({
    id,
    ref: `${T}/oppgave/${id}`,
    title: id,
    kind: "oving",
    level: null,
    source: null,
    rule_ids,
    parts: parts.map((label) => ({ label, prompt_md: "", hint_md: "", answers: [{ kind: self ? "tekst" : "tall" }] })),
});

// A (video): q1, tA (2 parts) · B: q2 · C (video): no items · Blandet: q3 (A+B), tAB (A+B), tNone (no rule, self-check)
const RULES = [
    { id: "a", label: "Første regel", video: true },
    { id: "b", label: "Andre regel", video: false },
    { id: "c", label: "Tredje regel (valgfri)", video: true },
];
const MC = [mc("q1", ["a"]), mc("q2", ["b"]), mc("q3", ["a", "b"])];
const TASKS = [task("tA", ["a"], ["a)", "b)"]), task("tAB", ["a", "b"]), task("tNone", [], ["a)"], true)];

const NOW = "2026-12-24T10:00:00Z";
const at = (s: number) => new Date(Date.parse(NOW) + s * 1000).toISOString();
const OPTS = { home: "Til 1T" };

function setup(rules = RULES, mcs = MC, tasks = TASKS) {
    const stations = buildStations(rules, mcs, tasks);
    const data: Record<string, ItemData> = lessonData(mcs, tasks);
    let S: FlowState = emptyState();
    const f = () => createFlow(stations, data, structuredClone(S), OPTS);
    // Runs a transition on a copy, like the React view does.
    const run = (fn: (fl: ReturnType<typeof createFlow>) => unknown) => {
        const s = structuredClone(S);
        const r = fn(createFlow(stations, data, s, OPTS));
        S = s;
        return r;
    };
    let clock = 10;
    /** Answers the current item: mc/svar row, or a rating for a self-check part. */
    const answer = (status: "correct" | "wrong" | "unchecked" = "correct") => {
        const fl = f();
        const { index, station } = fl.step(fl.cur());
        const it = station.items[fl.pos(index)];
        const d = data[it.key];
        if (it.self) d.rating = { value: status === "correct" ? "fikk-det-til" : "ikke", at: at(clock++) };
        else d.rows = [{ status, at: at(clock++) }, ...d.rows].slice(0, 2);
    };
    return { stations, data, f, run, answer, state: () => S, tick: () => at(clock++) };
}

test("partition: 2-rule MC and rule-less tasks go to «Blandet runde»; a practice with 0 items is no step", () => {
    const { stations, f } = setup();
    assert.deepEqual(stations.map((s) => s.id), ["a", "b", "c", MIXED]);
    assert.deepEqual(stations[0].items.map((i) => i.key), [`${T}/flervalg/q1`, `${T}/oppgave/tA#a)`, `${T}/oppgave/tA#b)`]);
    assert.deepEqual(stations[1].items.map((i) => i.key), [`${T}/flervalg/q2`]);
    assert.deepEqual(stations[2].steps, ["video", "rule"]);
    assert.deepEqual(stations[3].items.map((i) => i.key), [`${T}/flervalg/q3`, `${T}/oppgave/tAB#a)`, `${T}/oppgave/tNone#a)`]);
    assert.equal(stations[2].name, "Tredje regel");
    assert.deepEqual(f().all, ["a:video", "a:rule", "a:practice", "b:rule", "b:practice", "c:video", "c:rule", MIXED + ":practice"]);
    // Numbering in meeting order: Flervalg through the lesson, Langsvaroppgave 1a, 1b, 2, 3.
    assert.deepEqual(stations.flatMap((s) => s.items.map(label)), ["Flervalg 1", "Langsvaroppgave 1a", "Langsvaroppgave 1b", "Flervalg 2", "Flervalg 3", "Langsvaroppgave 2", "Langsvaroppgave 3"]);
});

test("empty «Blandet runde» is left out; signed out has no practice", () => {
    const st = buildStations(RULES, [mc("q1", ["a"])], [task("t", ["b"])]);
    assert.deepEqual(st.map((s) => s.id), ["a", "b", "c"]);
    const out = buildStations(RULES, MC, TASKS, false);
    assert.deepEqual(out.flatMap((s) => s.steps), ["video", "rule", "rule", "video", "rule", "gate"]);
    // Signed out: after the last rule comes the gate, never «Leksjonen er fullført» or a step count to finish.
    const f = createFlow(out, {}, emptyState(), OPTS);
    f.go("c:rule", NOW);
    assert.deepEqual(f.finish("done", NOW), { endCard: false, next: GATE + ":gate" });
    assert.equal(f.cur(), GATE + ":gate");
    f.go("a:video", NOW);
    assert.equal(f.bar().skip?.label, "Hopp over videoen");
});

test("skip a video, jump ahead from a practice, peek back from «Blandet runde»", () => {
    const { f, run } = setup();
    assert.equal(f().cur(), "a:video");
    assert.equal(f().bar().skip?.label, "Hopp over videoen");
    run((fl) => fl.finish("skip", NOW));
    assert.equal(f().cur(), "a:rule");
    assert.equal(f().st("a:video"), "skip");
    run((fl) => fl.finish("done", NOW)); // rule read
    assert.equal(f().cur(), "a:practice");
    // Jump ahead from the unfinished practice and read C's rule: it goes on to «Blandet runde».
    run((fl) => fl.go("c:rule", NOW));
    assert.equal(f().back(), null, "forward from a practice sets no return");
    assert.equal(f().bar().act.label, "Jeg har lest regelen");
    run((fl) => fl.finish("done", NOW));
    assert.equal(f().cur(), MIXED + ":practice");
    // Back from the unfinished Blandet runde to a done rule: «Tilbake til … · Fortsett».
    run((fl) => fl.go("c:rule", NOW));
    const peek = f().bar();
    assert.equal(peek.lead, "Tilbake til");
    assert.equal(peek.act.label, "Fortsett");
});

test("skip then return, video and rule steps only: the skipped video comes back last", () => {
    const { f, run } = setup(RULES, [], []);
    assert.deepEqual(f().all, ["a:video", "a:rule", "b:rule", "c:video", "c:rule"]);
    run((fl) => fl.finish("skip", NOW));
    run((fl) => fl.finish("done", NOW));
    run((fl) => fl.finish("done", NOW));
    assert.equal(f().cur(), "c:video");
    const end = run((fl) => fl.finish("done", NOW));
    assert.deepEqual(end, { endCard: true, next: "c:rule" });
    run((fl) => fl.go("c:rule", NOW));
    run((fl) => fl.finish("done", NOW));
    assert.equal(f().cur(), "a:video", "the only open step is the skipped video");
    assert.equal(f().bar().skip?.label, "Hopp over (leksjonen blir ikke fullført)");
    // On a done step before it: «Du mangler 1 steg» + «Gå til steget».
    run((fl) => fl.go("c:rule", NOW));
    const m = f().bar();
    assert.equal(m.lead, "Du mangler 1 steg");
    assert.equal(m.bold, "Se videoen om første regel");
    assert.deepEqual(m.act, { label: "Gå til steget", action: { t: "go", to: "a:video" } });
    run((fl) => fl.go("a:video", NOW));
    const last = run((fl) => fl.finish("done", NOW));
    assert.deepEqual(last, { endCard: true, next: null }, "end card says «Leksjonen er fullført»");
    assert.equal(f().bar().bold, "Leksjonen er fullført");
});

test("peek back from a practice and return (rule, video), S.from", () => {
    const { f, run, answer } = setup();
    run((fl) => fl.go("a:practice", NOW));
    answer("correct");
    run((fl) => fl.nextItem()); // at item 2 of 3
    run((fl) => fl.go("a:rule", NOW)); // peek
    assert.equal(f().back()?.key, "a:practice");
    let b = f().bar();
    assert.equal(b.lead, "Tilbake til");
    assert.equal(b.bold, "Øv på første regel · 2 av 3");
    assert.equal(b.act.label, "Jeg har lest regelen, tilbake");
    run((fl) => fl.finish("done", NOW));
    assert.equal(f().cur(), "a:practice");
    assert.equal(f().pos(0), 1, "resumes at the item it left");
    assert.equal(f().back(), null);
    // Video peek: the end card's next step is the practice.
    run((fl) => fl.go("a:video", NOW));
    b = f().bar();
    assert.equal(b.skip?.label, "Tilbake uten å se videoen");
    const r = run((fl) => fl.finish("done", NOW)) as { endCard: boolean; next: string };
    assert.deepEqual(r, { endCard: true, next: "a:practice" });
    run((fl) => fl.go(r.next, NOW));
    assert.equal(f().cur(), "a:practice");
    assert.equal(f().pos(0), 1);
});

test("peek from a finished practice sets no return", () => {
    const { f, run, answer } = setup();
    run((fl) => fl.go("b:practice", NOW));
    answer("correct");
    run((fl) => fl.nextItem());
    assert.equal(f().st("b:practice"), "done");
    run((fl) => fl.go("b:rule", NOW));
    assert.equal(f().back(), null);
    assert.equal(f().bar().act.label, "Jeg har lest regelen");
});

test("peek back from «Blandet runde» item 1 and return", () => {
    const { f, run } = setup();
    run((fl) => fl.go(MIXED + ":practice", NOW));
    assert.equal(f().pos(3), 0);
    run((fl) => fl.go("b:rule", NOW));
    assert.equal(f().back()?.key, MIXED + ":practice");
    assert.equal(f().bar().bold, "Blandet runde med alle reglene · 1 av 3");
    run((fl) => fl.finish("done", NOW));
    assert.equal(f().cur(), MIXED + ":practice");
});

test("forward one and two hops", () => {
    const { f, run } = setup();
    // Forward from a practice clears the return at once.
    run((fl) => fl.go("b:practice", NOW));
    run((fl) => fl.go("c:video", NOW));
    assert.equal(f().back(), null);
    // Peek back two steps, then forward one hop (still before the practice): the return stays.
    run((fl) => fl.go("b:practice", NOW));
    run((fl) => fl.go("a:practice", NOW)); // another unfinished practice: that one is the work now
    assert.equal(f().back(), null);
    run((fl) => fl.go("b:practice", NOW));
    run((fl) => fl.go("a:rule", NOW));
    assert.equal(f().back()?.key, "b:practice");
    run((fl) => fl.go("b:rule", NOW));
    assert.equal(f().back()?.key, "b:practice", "one hop forward, still before the practice");
    run((fl) => fl.go("c:video", NOW));
    assert.equal(f().back(), null, "past the practice: the return is dropped");
});

test("two tries: a part is finished after 2 wrong rows; MC after one answer; self-check after a rating", () => {
    const { f, run, answer } = setup();
    run((fl) => fl.go("a:practice", NOW));
    assert.equal(f().bar().act.label, "Svar for å gå videre");
    answer("wrong"); // MC: one try
    assert.equal(f().bar().act.label, "Neste oppgave");
    run((fl) => fl.nextItem());
    answer("wrong");
    assert.equal(f().bar().act.disabled, true, "one wrong try: not finished");
    answer("wrong");
    assert.equal(f().bar().act.label, "Neste oppgave");
    run((fl) => fl.nextItem());
    answer("unchecked");
    assert.equal(f().bar().act.label, "Se resultatet");
    run((fl) => fl.go(MIXED + ":practice", NOW));
    run((fl) => fl.nextItem());
    run((fl) => fl.nextItem());
    assert.equal(f().bar(false).act.label, "Vis løsningsforslag for å gå videre");
    assert.equal(f().bar(true).act.label, "Velg hvordan det gikk");
    answer("correct");
    assert.equal(f().bar().act.label, "Se resultatet");
});

test("retry after «Øv på nytt»: older rows don't count, the practice stays done", () => {
    const { f, run, answer, tick, data } = setup();
    run((fl) => fl.go("a:practice", NOW));
    for (let k = 0; k < 3; k++) {
        answer("correct");
        run((fl) => fl.nextItem());
    }
    assert.equal(f().result().headline, "3 av 3 riktige.");
    assert.equal(f().st("a:practice"), "done");
    run((fl) => fl.retry(tick()));
    assert.equal(f().pos(0), 0);
    assert.equal(f().item(0, f().stations[0].items[0]).finished, false);
    assert.equal(f().st("a:practice"), "done");
    assert.equal(f().attempt(0).n, 1);
    answer("wrong");
    run((fl) => fl.nextItem());
    assert.equal(f().pos(0), 1);
    // A reload on another device (no local state): finished items follow the account.
    const g = createFlow(f().stations, data, emptyState(), OPTS);
    assert.equal(g.pos(0), 3);
    assert.equal(g.st("a:practice"), "done");
});

test("last missing practice skipped: «Du mangler 1 steg» + «Øv på nytt»; «fullført» only when all done", () => {
    const { f, run, answer, tick } = setup(RULES.slice(0, 2), [mc("q1", ["a"]), mc("q2", ["b"])], []);
    const steps = f().all;
    assert.deepEqual(steps, ["a:video", "a:rule", "a:practice", "b:rule", "b:practice"]);
    run((fl) => fl.finish("done", NOW)); // video: end card
    run((fl) => fl.go("a:rule", NOW));
    run((fl) => fl.finish("done", NOW));
    answer("correct");
    run((fl) => fl.nextItem());
    assert.equal(f().result().primary?.label, "Neste: Les regelen: Andre regel");
    run((fl) => fl.go("b:rule", NOW));
    run((fl) => fl.finish("done", NOW));
    assert.equal(f().cur(), "b:practice");
    run((fl) => fl.skipItem());
    assert.equal(f().st("b:practice"), "skip");
    let b = f().bar();
    assert.equal(b.lead, "Du mangler 1 steg");
    assert.equal(b.act.label, "Øv på nytt");
    const r = f().result();
    assert.equal(r.primary, null);
    assert.deepEqual(r.again, { label: "Du mangler 1 steg: Øv på nytt", primary: true });
    assert.deepEqual(r.missed, ["Flervalg 2"]);
    assert.notEqual(b.bold, "Leksjonen er fullført");
    run((fl) => fl.retry(tick()));
    assert.equal(f().st("b:practice"), "started");
    answer("correct");
    run((fl) => fl.nextItem());
    b = f().bar();
    assert.equal(b.bold, "Leksjonen er fullført");
    assert.equal(b.act.label, "Til 1T");
    assert.equal(f().result().primary?.label, "Leksjonen er fullført: til 1T");
    assert.deepEqual(f().counts(), { total: 5, done: 5, skipped: 0, cur: 5 });
});

test("a skipped practice at its result restarts when the learner goes back to it", () => {
    const { f, run, tick } = setup();
    // Half way through: «started», with «1 av 3 gjort» on the chip.
    run((fl) => fl.go("a:practice", NOW));
    run((fl) => fl.skipItem());
    assert.equal(f().st("a:practice"), undefined, "no skip mark until the result");
    run((fl) => fl.skipItem());
    run((fl) => fl.skipItem());
    assert.equal(f().st("a:practice"), "skip");
    run((fl) => fl.retry(tick()));
    run((fl) => fl.skipItem());
    assert.equal(f().st("a:practice"), "started");
    run((fl) => fl.go("c:video", NOW));
    assert.equal(f().st("a:practice"), "started");
    assert.equal(f().chipNote(0, "practice"), " · 1 av 3 gjort");
    // At the result: going back restarts it.
    run((fl) => fl.go("b:practice", NOW));
    run((fl) => fl.skipItem());
    assert.equal(f().st("b:practice"), "skip");
    run((fl) => fl.go("c:video", NOW));
    assert.equal(f().st("b:practice"), "skip");
    assert.equal(f().chipNote(1, "practice"), " · hoppet over");
    run((fl) => fl.go("b:practice", tick()));
    assert.equal(f().pos(1), 0);
    assert.equal(f().attempt(1).n, 1);
});

test("server marks count: video seen / rule read from the lesson", () => {
    const rules = RULES.map((r) => ({ ...r, video_seen: r.id === "a", rule_read: r.id === "a" }));
    const { f } = setup(rules);
    assert.equal(f().st("a:video"), "done");
    assert.equal(f().st("a:rule"), "done");
    assert.equal(f().counts().done, 2);
    const s: Station = f().stations[0];
    assert.equal(s.seen && s.read, true);
});

test("locked (waiting for consent): skipping never wraps into practice; ends on a closing card", () => {
    const stations = buildStations(RULES, MC, TASKS);
    const data = lessonData(MC, TASKS);
    const S: FlowState = emptyState();
    const fl = () => createFlow(stations, data, S, { ...OPTS, locked: true });
    const steps: string[] = [];
    for (let n = 0; n < 12; n++) {
        const f = fl();
        steps.push(f.cur());
        const b = f.bar();
        if (!b.skip && b.act.disabled) break;
        const a = b.act.action ?? b.skip!.action;
        if (a?.t === "finish") f.finish(a.how, NOW);
        else if (a?.t === "play") f.finish("done", NOW);
        else if (a?.t === "go") f.go(a.to, NOW);
        else assert.fail(`unexpected action ${JSON.stringify(a)}`);
    }
    const end = fl().bar();
    assert.equal(end.lead, "Venter på samtykke fra foresatt");
    assert.equal(end.skip, null);
    // Videos were played (not skipped) in this walk, so nothing is left to do: no action at all.
    assert.equal(end.act.action, null);
    // A locked learner never gets «Tilbake til» into a practice.
    assert.equal(fl().back(), null);
    // It ends well before the cap (the bug looped through the practices forever).
    assert.ok(steps.length < 12, steps.join(" "));
    assert.ok(!steps.some((k) => k.endsWith(":practice")), steps.join(" "));
});

test("a fresh device opens on the first step not done", () => {
    const stations = buildStations(RULES, MC, TASKS);
    stations[0].seen = true;
    stations[0].read = true;
    const f = createFlow(stations, lessonData(MC, TASKS), emptyState(), OPTS);
    assert.equal(f.cur(), "a:practice");
});

test("locked: the closing card offers a video the learner skipped", () => {
    const stations = buildStations(RULES, MC, TASKS);
    const S: FlowState = emptyState();
    const f = () => createFlow(stations, lessonData(MC, TASKS), S, { ...OPTS, locked: true });
    f().finish("skip", NOW); // a:video skipped
    for (let n = 0; n < 8 && f().bar().lead !== "Venter på samtykke fra foresatt"; n++) {
        const a = f().bar().act.action ?? f().bar().skip?.action;
        if (a?.t === "go") f().go(a.to, NOW);
        else if (a?.t === "finish") f().finish(a.how, NOW);
        else if (a?.t === "play") f().finish("done", NOW);
    }
    const end = f().bar();
    assert.equal(end.lead, "Venter på samtykke fra foresatt");
    assert.deepEqual(end.act.action, { t: "go", to: "a:video" });
    assert.equal(end.act.label, "Se videoen om første regel (du hoppet over den)");
    // Opening it keeps the video's own bar: play, and no skip link that leads nowhere.
    f().go("a:video", NOW);
    const vb = f().bar();
    assert.deepEqual(vb.act.action, { t: "play" });
    assert.equal(vb.skip, null);
});

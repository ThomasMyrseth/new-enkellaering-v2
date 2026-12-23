// The lesson's guided flow: one station per rule (Se video, Les regelen, Øv), then «Blandet runde».
// Ported from the approved prototype's script (docs/superpowers/specs/2026-12-24-kurs-lesson-flow-prototype.html),
// with the item rules of the plan's State section (docs/superpowers/specs/2026-12-24-kurs-lesson-flow-design.md).
// Pure: no React, no window, no Date.now(). State is keyed by rule id and item ref+part, never by index.
// Tested with `npm test` (lib/kursFlow.test.ts).
import type { KursPart, KursTask, McQuestion, RatingRow, ResultRow } from "@/types/kurs";

/** `gate`: signed out, the last step is the «Lag gratis konto» card instead of any practice. */
export type StepKind = "video" | "rule" | "practice" | "gate";
/** `<station id>:<kind>`; a station id is a rule id or MIXED. */
export type StepKey = string;
type Step = [number, StepKind];

/** Station ids of «Blandet runde» and the signed-out gate. Not valid KB slugs, so they never clash with a rule id. */
export const MIXED = "*blandet";
export const GATE = "*gate";
const END = "*end";

export const checkable = (p: KursPart) => p.answers.some((a) => a.kind !== "tekst");

export type Item = { key: string; num: string; self: boolean } & ({ type: "mc"; q: McQuestion } | { type: "task"; task: KursTask; part: KursPart });

export type Station = {
    id: string;
    name: string;
    mixed: boolean;
    steps: StepKind[];
    items: Item[];
    /** From the server: the video seen / the rule read. */
    seen: boolean;
    read: boolean;
};

/** The learner's rows for an item: the lesson's plus the ones made on this page. Rows newest first. */
export type ItemData = { rows: ResultRow[]; rating: RatingRow | null };

export type Attempt = { n: number; start: string | null; pos: string | null; skipped: string[] };

/** What localStorage keeps. `done` holds local marks; the server's marks and finished items are added on top. */
export type FlowState = { cur: StepKey | null; done: Record<StepKey, "done" | "skip">; from: string | null; att: Record<string, Attempt> };

export const emptyState = (): FlowState => ({ cur: null, done: {}, from: null, att: {} });

export type RuleIn = { id: string; label: string; video: boolean; video_seen?: boolean; rule_read?: boolean };

/**
 * Stations in topic order, then «Blandet runde». A station's practice: MC whose `rule_ids` is exactly that rule, and
 * tasks whose `rule_ids` is exactly that rule. Everything else (2+ rules, no rule, an unknown rule) is «Blandet runde».
 * A practice with 0 items is no step; an empty «Blandet runde» is left out. `practice: false` (signed out): no practice,
 * and one gate step at the end.
 */
export function buildStations(rules: RuleIn[], mc: McQuestion[], tasks: KursTask[], practice = true): Station[] {
    const own = (ids: string[]) => (ids.length === 1 && rules.some((r) => r.id === ids[0]) ? ids[0] : MIXED);
    const parts = (t: KursTask): Item[] =>
        t.parts.map((p) => ({ type: "task", task: t, part: p, key: `${t.ref}#${p.label}`, num: "", self: !checkable(p) }));
    const itemsFor = (id: string): Item[] =>
        practice
            ? [
                  ...mc.filter((q) => own(q.rule_ids) === id).map((q): Item => ({ type: "mc", q, key: q.ref, num: "", self: false })),
                  ...tasks.filter((t) => own(t.rule_ids ?? []) === id).flatMap(parts),
              ]
            : [];
    const stations: Station[] = rules.map((r) => {
        const items = itemsFor(r.id);
        const steps: StepKind[] = [...(r.video ? (["video"] as const) : []), "rule", ...(items.length ? (["practice"] as const) : [])];
        return { id: r.id, name: r.label.replace(/\s*\(.*\)$/, ""), mixed: false, steps, items, seen: !!r.video_seen, read: !!r.rule_read };
    });
    const mixed = itemsFor(MIXED);
    if (mixed.length) stations.push({ id: MIXED, name: "Blandet runde", mixed: true, steps: ["practice"], items: mixed, seen: false, read: false });
    if (!practice && rules.length) stations.push({ id: GATE, name: "Øv med svarsjekk", mixed: true, steps: ["gate"], items: [], seen: false, read: false });
    // Long-answer tasks are numbered in the order the student meets them: 1, 2, 3a, 3b, 4. Flervalg 1, 2, 3 …
    let n = 0;
    let m = 0;
    let last: KursTask | null = null;
    for (const it of stations.flatMap((s) => s.items)) {
        if (it.type === "mc") it.num = String(++m);
        else {
            if (it.task !== last) (n++, (last = it.task));
            it.num = n + (it.task.parts.length > 1 ? "abcdefghij"[it.task.parts.indexOf(it.part)] : "");
        }
    }
    return stations;
}

/** The lesson's own rows per item key (MC `answers`, part `results`/`rating`). Missing fields count as empty. */
export function lessonData(mc: McQuestion[], tasks: KursTask[]): Record<string, ItemData> {
    const d: Record<string, ItemData> = {};
    for (const q of mc) d[q.ref] = { rows: q.answers ?? [], rating: null };
    for (const t of tasks) for (const p of t.parts) d[`${t.ref}#${p.label}`] = { rows: p.results ?? [], rating: p.rating ?? null };
    return d;
}

const RIGHT_RATINGS = ["fikk-det-til", "ok"];
const after = (at: string, start: string | null) => start === null || Date.parse(at) > Date.parse(start);

export type ItemState = {
    /** Rows after the attempt start, newest first. */
    rows: ResultRow[];
    rating: RatingRow | null;
    /** Wrong tries in this attempt. */
    tries: number;
    finished: boolean;
    right: boolean;
};

/**
 * An item is finished in the attempt when, after the attempt start, it has a correct or unchecked answer, or 2 answer
 * rows, or (self-check part) a rating. MC has one try: «Riktig svar» is shown after the first answer. With no attempt
 * start, "after" means "ever", so finished items follow the account.
 */
export function itemState(it: Item, d: ItemData | undefined, start: string | null): ItemState {
    const rows = (d?.rows ?? []).filter((r) => after(r.at, start));
    const rating = d?.rating && after(d.rating.at, start) ? d.rating : null;
    const tries = rows.filter((r) => r.status === "wrong").length;
    const finished = it.type === "mc" ? rows.length > 0 : rows.some((r) => r.status !== "wrong") || rows.length >= 2 || (it.self && !!rating);
    const right = it.self ? !!rating && RIGHT_RATINGS.includes(rating.value) : it.type === "mc" ? rows[0]?.status === "correct" : rows.some((r) => r.status === "correct");
    return { rows, rating, tries, finished, right };
}

export type Action =
    | { t: "go"; to: StepKey }
    | { t: "next" }
    | { t: "skipItem" }
    | { t: "retry" }
    | { t: "play" }
    | { t: "finish"; how: "done" | "skip" }
    | { t: "home" }
    | null;
export type Btn = { label: string; action: Action; disabled?: boolean };
/** The bottom bar (and the rule step's in-page button). Prototype `txt` = `lead<b>bold</b>`. */
export type BarModel = { lead: string; bold: string | null; act: Btn; skip: Btn | null };
export type StepStatus = "done" | "skip" | "started" | undefined;

type Opts = {
    /** «Til 1T». */
    home: string;
    /** Pending learner: practice can't be answered. */
    locked?: boolean;
};

const lower = (s: string) => (/^[A-ZÆØÅ][a-zæøå]/.test(s) ? s[0].toLowerCase() + s.slice(1) : s);
export const LABELS: Record<StepKind, [string, string]> = { video: ["Se video", "Video"], rule: ["Les regelen", "Regel"], practice: ["Øv", "Øv"], gate: ["Øv med svarsjekk", "Øv"] };

/**
 * Queries and transitions over one state. Transitions mutate `S`: give them a copy (`structuredClone`).
 * `now` is the server's time (the lesson's `now`, advanced on this page), used as a new attempt's start.
 */
export function createFlow(stations: Station[], data: Record<string, ItemData>, S: FlowState, opts: Opts) {
    const all: Step[] = stations.flatMap((s, i) => s.steps.map((k): Step => [i, k]));
    const key = ([i, k]: Step): StepKey => `${stations[i].id}:${k}`;
    const parse = (sk: StepKey | null): Step | null => all.find((x) => key(x) === sk) ?? null;
    const ix = (x: Step) => all.findIndex(([a, b]) => a === x[0] && b === x[1]);
    const sIx = (id: string | null) => stations.findIndex((s) => s.id === id);
    const att = (i: number): Attempt => S.att[stations[i].id] ?? { n: 0, start: null, pos: null, skipped: [] };
    const own = (i: number): Attempt => (S.att[stations[i].id] ??= { n: 0, start: null, pos: null, skipped: [] });
    const item = (i: number, it: Item) => itemState(it, data[it.key], att(i).start);
    const allFinished = (i: number) => stations[i].items.every((it) => item(i, it).finished);

    if (S.from !== null && !stations[sIx(S.from)]?.steps.includes("practice")) S.from = null;
    const cur = (): Step => parse(S.cur) ?? all[0];

    /** Position in the station's practice; items.length = the result. Without a stored one: the first open item. */
    function pos(i: number): number {
        const a = att(i);
        const items = stations[i].items;
        if (a.pos === END) return items.length;
        const k = items.findIndex((x) => x.key === a.pos);
        if (k >= 0) return k;
        const j = items.findIndex((x) => !item(i, x).finished && !a.skipped.includes(x.key));
        return j < 0 ? items.length : j;
    }
    const setPos = (i: number, p: number) => (own(i).pos = p >= stations[i].items.length ? END : stations[i].items[p].key);
    const unfinished = (i: number) => pos(i) < stations[i].items.length;
    const back = (): Step | null => (S.from && !opts.locked ? (all.find(([a, b]) => a === sIx(S.from) && b === "practice") ?? null) : null);
    const isDone = ([i, k]: Step) =>
        k !== "gate" && (S.done[key([i, k])] === "done" || (k === "video" ? stations[i].seen : k === "rule" ? stations[i].read : allFinished(i)));
    if (!parse(S.cur)) S.cur = all.length ? key(all.find((x) => !isDone(x)) ?? all[0]) : null;
    const busy = (i: number) => {
        const c = cur();
        return unfinished(i) && ((c[0] === i && c[1] === "practice") || S.from === stations[i].id);
    };
    function st(i: number, k: StepKind): StepStatus {
        const v = isDone([i, k]) ? "done" : S.done[key([i, k])] === "skip" ? "skip" : undefined;
        return v === "skip" && k === "practice" && (busy(i) || (pos(i) > 0 && unfinished(i))) ? "started" : v;
    }
    function nextOf(i: number, k: StepKind): Step | null {
        const b = back();
        if (b && !(k === "practice" && unfinished(i))) return b;
        const at = ix([i, k]);
        const open = ([a, c]: Step) =>
            !isDone([a, c]) && !(a === i && c === k) && !(opts.locked && (c === "practice" || S.done[key([a, c])] === "skip"));
        return all.slice(at + 1).find(open) ?? all.slice(0, at).find(open) ?? null;
    }
    function name([i, k]: Step): string {
        const s = stations[i];
        if (k === "gate") return "Lag gratis konto for å øve";
        return k === "video" ? `Se videoen om ${lower(s.name)}` : k === "rule" ? `Les regelen: ${s.name}` : s.mixed ? "Blandet runde med alle reglene" : `Øv på ${lower(s.name)}`;
    }
    const missing = () => all.filter(([i, k]) => st(i, k) !== "done");
    const backBold = () => {
        const b = back()!;
        return `${name(b)} · ${pos(b[0]) + 1} av ${stations[b[0]].items.length}`;
    };

    function newAttempt(i: number, now: string) {
        // A practice once done stays done when the learner practises again.
        if (allFinished(i)) S.done[key([i, "practice"])] = "done";
        const a = own(i);
        S.att[stations[i].id] = { n: a.n + 1, start: now, pos: stations[i].items[0]?.key ?? END, skipped: [] };
    }

    function go(toKey: StepKey, now: string) {
        const to = parse(toKey);
        if (!to) return;
        const [i, k] = to;
        const c = parse(S.cur);
        if (k === "practice" && st(i, k) === "skip" && pos(i) >= stations[i].items.length) newAttempt(i, now);
        if (k === "practice" && unfinished(i)) S.from = null;
        else if (c && c[1] === "practice" && unfinished(c[0])) S.from = ix(to) < ix(c) ? stations[c[0]].id : null;
        else if (back() && ix(to) > ix(back()!)) S.from = null;
        S.cur = key(to);
        if (k === "practice" && !att(i).pos) setPos(i, pos(i));
    }

    /** Returns whether the video end card shows, and its next step (null: the lesson is complete). */
    function finish(how: "done" | "skip", now: string): { endCard: boolean; next: StepKey | null } {
        const [i, k] = cur();
        const again = st(i, k) === "done";
        S.done[key([i, k])] = how;
        const n = nextOf(i, k);
        if (k === "video" && how === "done") return { endCard: !again, next: n && key(n) };
        if (n) go(key(n), now);
        return { endCard: false, next: n && key(n) };
    }

    function nextItem() {
        const [i] = cur();
        const p = pos(i) + 1;
        setPos(i, p);
        if (p >= stations[i].items.length && !isDone([i, "practice"])) S.done[key([i, "practice"])] = "skip";
    }

    function skipItem() {
        const [i] = cur();
        const it = stations[i].items[pos(i)];
        if (it) own(i).skipped.push(it.key);
        nextItem();
    }

    function retry(now: string) {
        S.from = null;
        newAttempt(cur()[0], now);
    }

    /** The prototype's bar(). `shown`: the self-check solution is open. */
    function bar(shown = false): BarModel {
        const c = cur();
        const [i, k] = c;
        const s = stations[i];
        const n = nextOf(i, k);
        const p = pos(i);
        const goN: Action = n && { t: "go", to: key(n) };
        // Locked (waiting for parental consent): once nothing but practice is left, stop on a closing card.
        if (opts.locked && !n && (k === "practice" || isDone(c))) {
            const sv = all.find((x) => x[1] === "video" && S.done[key(x)] === "skip" && !isDone(x) && ix(x) !== ix(c));
            return {
                lead: "Venter på samtykke fra foresatt",
                bold: "Øvingen åpner når foresatt har bekreftet kontoen",
                act: sv ? { label: `${name(sv)} (du hoppet over den)`, action: { t: "go", to: key(sv) } } : { label: "Venter på samtykke", action: null, disabled: true },
                skip: null,
            };
        }
        if (k === "practice" && p < s.items.length) {
            const it = s.items[p];
            const r = item(i, it);
            const bold = `${name(c)} · ${p + 1} av ${s.items.length}`;
            if (opts.locked) return { lead: "Du er her", bold, act: { label: "Venter på samtykke", action: null, disabled: true }, skip: { label: "Hopp over øvingen", action: { t: "finish", how: "skip" } } };
            if (r.finished || att(i).skipped.includes(it.key)) return { lead: "Du er her", bold, act: { label: p + 1 >= s.items.length ? "Se resultatet" : "Neste oppgave", action: { t: "next" } }, skip: null };
            const wait = it.self ? (shown ? "Velg hvordan det gikk" : "Vis løsningsforslag for å gå videre") : "Svar for å gå videre";
            return { lead: "Du er her", bold, act: { label: wait, action: null, disabled: true }, skip: { label: "Hopp over oppgaven", action: { t: "skipItem" } } };
        }
        const b = back();
        const here = b ? { lead: "Tilbake til", bold: backBold() } : { lead: "Du er her", bold: name(c) };
        if (k === "gate") return { ...here, act: { label: "Lag gratis konto", action: null }, skip: null };
        if (st(i, k) === "done" || (k === "practice" && st(i, k))) {
            const miss = missing();
            const later = !!n && ix(n) > ix(c);
            if (!miss.length) return { lead: "", bold: "Leksjonen er fullført", act: { label: opts.home, action: { t: "home" } }, skip: null };
            if (!n) return { lead: "Du mangler 1 steg", bold: name(c), act: { label: "Øv på nytt", action: { t: "retry" } }, skip: null };
            if (b && !(k === "practice" && unfinished(i))) return { lead: "Tilbake til", bold: backBold(), act: { label: "Fortsett", action: { t: "go", to: key(b) } }, skip: null };
            if (later) return { lead: "Neste steg", bold: name(n), act: { label: "Gå videre", action: goN }, skip: null };
            return { lead: `Du mangler ${miss.length} steg`, bold: name(n), act: { label: "Gå til steget", action: goN }, skip: null };
        }
        if (k === "video")
            return {
                ...here,
                act: { label: "Spill av videoen", action: { t: "play" } },
                skip: opts.locked && !n ? null : { label: b ? "Tilbake uten å se videoen" : n ? "Hopp over videoen" : "Hopp over (leksjonen blir ikke fullført)", action: { t: "finish", how: "skip" } },
            };
        if (k === "rule") return { ...here, act: { label: b ? "Jeg har lest regelen, tilbake" : "Jeg har lest regelen", action: { t: "finish", how: "done" } }, skip: null };
        return { lead: "Du er her", bold: name(c), act: { label: "Se resultatet", action: { t: "next" } }, skip: null };
    }

    /** The result card of the current practice: «N av M riktige», the missed items, one primary action, «Øv på nytt». */
    function result() {
        const c = cur();
        const [i] = c;
        const s = stations[i];
        const rs = s.items.map((it) => item(i, it));
        const right = rs.filter((r) => r.right).length;
        const n = nextOf(i, "practice");
        const miss = missing().length;
        const b = back();
        let primary: Btn | null = null;
        if (n) primary = { label: b ? `Tilbake til: ${backBold()}` : `${ix(n) > ix(c) ? "Neste" : `Du mangler ${miss} steg`}: ${name(n)}`, action: { t: "go", to: key(n) } };
        else if (!miss) primary = { label: `Leksjonen er fullført: ${lower(opts.home)}`, action: { t: "home" } };
        const again = `${!n && miss ? "Du mangler 1 steg: " : ""}${s.items.length > 1 ? `Øv på nytt (alle ${s.items.length})` : "Øv på nytt"}`;
        return {
            headline: `${right} av ${s.items.length} ${s.items.length === 1 ? "riktig" : "riktige"}.`,
            missed: s.items.filter((_, j) => !rs[j].right).map(label),
            primary,
            again: { label: again, primary: !n && miss > 0 },
        };
    }

    /** Dots over the practice: r right, w finished not right, s skipped, c current. */
    function dots(i: number): ("r" | "w" | "s" | "c" | "")[] {
        const p = pos(i);
        return stations[i].items.map((it, j) => {
            const r = item(i, it);
            return r.right ? "r" : r.finished ? "w" : att(i).skipped.includes(it.key) ? "s" : j === p ? "c" : "";
        });
    }

    function counts() {
        const done = all.filter(([i, k]) => st(i, k) === "done").length;
        const skipped = all.filter(([i, k]) => st(i, k) === "skip").length;
        return { total: all.length, done, skipped, cur: ix(cur()) + 1 };
    }

    /** «· hoppet over» / «· 2 av 5 gjort» after a rail chip. */
    function chipNote(i: number, k: StepKind): string {
        const d = st(i, k);
        if (d === "skip") return " · hoppet over";
        if (k === "practice" && pos(i) > 0 && unfinished(i)) return ` · ${pos(i)} av ${stations[i].items.length} gjort`;
        return "";
    }

    return {
        stations,
        all: all.map(key),
        cur: () => key(cur()),
        step: (sk: StepKey) => {
            const x = parse(sk)!;
            return { station: stations[x[0]], index: x[0], kind: x[1] };
        },
        st: (sk: StepKey) => {
            const x = parse(sk);
            return x ? st(x[0], x[1]) : undefined;
        },
        name: (sk: StepKey) => name(parse(sk)!),
        nextOf: (sk: StepKey) => {
            const x = parse(sk)!;
            const n = nextOf(x[0], x[1]);
            return n && key(n);
        },
        back: () => {
            const b = back();
            return b && { key: key(b), text: backBold() };
        },
        pos: (i: number) => pos(i),
        item: (i: number, it: Item) => item(i, it),
        attempt: (i: number) => att(i),
        isSkipped: (i: number, it: Item) => att(i).skipped.includes(it.key),
        missing: () => missing().map(key),
        counts,
        chipNote,
        dots,
        bar,
        result,
        go,
        finish,
        nextItem,
        skipItem,
        retry,
    };
}

export type Flow = ReturnType<typeof createFlow>;

export const label = (it: Item) => `${it.type === "mc" ? "Flervalg" : "Langsvaroppgave"} ${it.num}`;

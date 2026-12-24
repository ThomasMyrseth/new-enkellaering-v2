"use client";

import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { useRouter } from "next/navigation";
import { Check, Lock, Pencil, Play, Text } from "lucide-react";

import { Button } from "@/components/ui/button";
import { Markdown } from "@/components/pensum/Markdown";
import { BulletList, FigureCard, bulletItems } from "@/components/pensum/ChapterOverview";
import { McItem, type McInfo } from "@/components/kurs/McPanel";
import { SelfItem, TaskItem, type PartInfo } from "@/components/kurs/TaskPanel";
import { Bar, Card, Crumbs, ErrorCard, Gate, TAP, YELLOW, muted, useKursSession } from "@/components/kurs/ui";
import { embedUrl, kursApi, kursErrorText, kursUserId, parseYoutube, shortName } from "@/lib/kurs";
import {
    GATE,
    LABELS,
    buildStations,
    createFlow,
    emptyState,
    label,
    lessonData,
    type Action,
    type BarModel,
    type Flow,
    type FlowState,
    type Item,
    type ItemData,
    type StepKind,
    type Station,
} from "@/lib/kursFlow";
import { cn } from "@/lib/utils";
import type { KursLesson, RatingRow, ResultRow } from "@/types/kurs";
import type { Figure, RuleItem } from "@/types/pensum";

type Props = {
    subject: { id: string; name: string };
    chapter: { id: string; title: string };
    topic: { id: string; title: string; rules: RuleItem[]; rules_md: string; intro_md: string; key_points_md: string };
    /** The chapter's interactive figures, shown on every lesson of the chapter as on the Pensumhjelp topic page. */
    figures: Figure[];
};

type Info = McInfo & PartInfo;

/** Text that may hold $math$: plain when it has none. */
function Txt({ s }: { s: string }) {
    return s.includes("$") ? <Markdown className="inline-block [&_p]:inline">{s}</Markdown> : <>{s}</>;
}

const ICON: Record<StepKind, typeof Play> = { video: Play, rule: Text, practice: Pencil, gate: Lock };

/** Saved flow state: an object with the keys of FlowState, else a fresh one. */
function readState(key: string | null): FlowState {
    if (!key) return emptyState();
    try {
        const v = JSON.parse(localStorage.getItem(key) ?? "null");
        return v && typeof v === "object" && v.done && v.att ? { ...emptyState(), ...v } : emptyState();
    } catch {
        return emptyState();
    }
}

export function LessonView({ subject, chapter, topic, figures }: Props) {
    const session = useKursSession();
    const router = useRouter();
    const topicRef = `${subject.id}/${chapter.id}/${topic.id}`;
    const learner = session.learner;
    const [lesson, setLesson] = useState<KursLesson | null>(null);
    const [error, setError] = useState<string | null>(null);
    const [pending, setPending] = useState(false);
    const [data, setData] = useState<Record<string, ItemData>>({});
    const [info, setInfo] = useState<Record<string, Info>>({});
    const [S, setS] = useState<FlowState>(emptyState);
    const [storeKey, setStoreKey] = useState<string | null>(null);
    const [shown, setShown] = useState<Record<string, boolean>>({});
    const [end, setEnd] = useState<{ next: string | null } | null>(null);
    // The server's clock: the lesson's `now`, advanced by the time spent on this page. A new attempt starts there.
    const clock = useRef({ base: 0, at: 0 });
    const serverNow = () => new Date(clock.current.base + performance.now() - clock.current.at).toISOString();

    const load = useCallback(() => {
        setError(null);
        Promise.all([kursApi.lesson(subject.id, chapter.id, topic.id), kursApi.me().catch(() => null)]).then(([l, me]) => {
            // An old backend sends no `now`; then every row is made on this page and the local clock is consistent.
            clock.current = { base: (l.now && Date.parse(l.now)) || Date.now(), at: performance.now() };
            const uid = kursUserId();
            const key = uid ? `kurs-lesson:${uid}:${topicRef}` : null;
            setPending(me?.status === "pending_parent");
            setData(lessonData(l.mc ?? [], l.tasks ?? []));
            const inf: Record<string, Info> = {};
            for (const q of l.mc ?? []) inf[q.ref] = { correct_option: q.correct_option, explanation_md: q.explanation_md };
            for (const t of l.tasks ?? []) for (const p of t.parts) inf[`${t.ref}#${p.label}`] = { solution_md: p.solution_md };
            setInfo(inf);
            setS(readState(key));
            setStoreKey(key);
            setLesson(l);
        }, (e) => setError(kursErrorText(e)));
    }, [subject.id, chapter.id, topic.id, topicRef]);

    useEffect(() => {
        if (learner) load();
    }, [learner, load]);
    useEffect(() => {
        if (storeKey) localStorage.setItem(storeKey, JSON.stringify(S));
    }, [S, storeKey]);

    const stations = useMemo(() => {
        const served = new Map((lesson?.rules ?? []).map((r) => [r.id, r]));
        const rules = topic.rules.map((r) => ({
            id: r.id,
            label: r.label,
            video: !!(r.video_url && parseYoutube(r.video_url)),
            video_seen: served.get(r.id)?.video_seen,
            rule_read: served.get(r.id)?.rule_read,
        }));
        return buildStations(rules, lesson?.mc ?? [], lesson?.tasks ?? [], !!lesson);
    }, [topic.rules, lesson]);

    const opts = useMemo(() => ({ home: `Til ${shortName(subject.name)}`, locked: pending }), [subject.name, pending]);
    const flow = useMemo(() => createFlow(stations, data, structuredClone(S), opts), [stations, data, S, opts]);

    // Transitions run on a copy of the latest state (refs: the end card's timer and the player call them later).
    const live = useRef({ S, stations, data, opts });
    live.current = { S, stations, data, opts };
    const heading = useRef<HTMLHeadingElement>(null);
    const focusNext = useRef(false);
    function update<R>(fn: (f: Flow) => R): R {
        const { S: s0, stations: st, data: d, opts: o } = live.current;
        const s = structuredClone(s0);
        const r = fn(createFlow(st, d, s, o));
        live.current.S = s;
        setS(s);
        focusNext.current = true;
        return r;
    }

    const curKey = flow.all.length ? flow.cur() : null;
    const posKey = curKey ? `${curKey}:${flow.pos(flow.step(curKey).index)}:${flow.attempt(flow.step(curKey).index).n}` : "";
    useEffect(() => {
        if (!focusNext.current) return;
        focusNext.current = false;
        const h = heading.current;
        if (!h) return;
        h.focus({ preventScroll: true });
        h.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
    }, [posKey]);

    const player = useRef<{ play: () => void } | null>(null);
    const playerBox = useRef<HTMLDivElement>(null);

    function finishStep(how: "done" | "skip") {
        const f = createFlow(live.current.stations, live.current.data, structuredClone(live.current.S), live.current.opts);
        const { kind, station } = f.step(f.cur());
        // Pending learners and signed-out visitors keep their marks locally only. A failed post is ignored.
        if (how === "done" && (kind === "video" || kind === "rule") && learner && !pending)
            kursApi.step({ kind, ref: `${topicRef}/regel/${station.id}` }).catch(() => {});
        const r = update((fl) => fl.finish(how, serverNow()));
        if (r.endCard) setEnd({ next: r.next });
    }

    function act(a: Action) {
        if (!a) return;
        setEnd(null);
        if (a.t === "go") update((f) => f.go(a.to, serverNow()));
        else if (a.t === "next") update((f) => f.nextItem());
        else if (a.t === "skipItem") update((f) => f.skipItem());
        else if (a.t === "retry") update((f) => f.retry(serverNow()));
        else if (a.t === "finish") finishStep(a.how);
        else if (a.t === "home") router.push(`/kurs/${subject.id}`);
        else if (a.t === "play") {
            playerBox.current?.scrollIntoView({ block: "center", behavior: "smooth" });
            player.current?.play();
        }
    }

    function addRow(key: string, row: ResultRow, inf: Info) {
        const r = { ...row, at: serverNow() };
        setData((d) => ({ ...d, [key]: { rows: [r, ...(d[key]?.rows ?? [])].slice(0, 2), rating: d[key]?.rating ?? null } }));
        setInfo((o) => ({ ...o, [key]: { ...o[key], ...Object.fromEntries(Object.entries(inf).filter(([, v]) => v !== undefined)) } }));
    }
    function addRating(key: string, rating: RatingRow) {
        setData((d) => ({ ...d, [key]: { rows: d[key]?.rows ?? [], rating: { ...rating, at: serverNow() } } }));
    }

    const header = (
        <>
            <Crumbs
                items={[
                    { label: "Kurs", href: "/kurs" },
                    { label: shortName(subject.name), href: `/kurs/${subject.id}` },
                    { label: chapter.title, href: `/kurs/${subject.id}` },
                ]}
            />
            <h1 className="text-[clamp(26px,5vw,40px)] font-semibold tracking-tight">{topic.title}</h1>
            {topic.intro_md && <Markdown className="max-w-3xl text-stone-700 dark:text-stone-300">{topic.intro_md}</Markdown>}
        </>
    );
    // Read-only extras below the path: not steps, nothing saved, so a finished lesson stays finished.
    const extras = (
        <div className="mt-6 flex flex-col gap-6">
            {topic.key_points_md && (
                <section aria-labelledby="keypoints-heading" className="flex flex-col gap-3">
                    <div>
                        <h2 id="keypoints-heading" className="text-xl font-semibold">
                            Nøkkelpunkter
                        </h2>
                        <p className={cn("text-sm", muted)}>Valgfritt: korte tips for hele temaet.</p>
                    </div>
                    <BulletList md={topic.key_points_md} className="bg-white dark:bg-stone-950" />
                </section>
            )}
            {figures.length > 0 && (
                <section aria-labelledby="figures-heading" className="flex flex-col gap-3">
                    <div>
                        <h2 id="figures-heading" className="text-xl font-semibold">
                            {figures.length === 1 ? "Utforsk figuren" : "Utforsk figurene"}
                        </h2>
                        <p className={cn("text-sm", muted)}>Valgfritt: prøv selv ved å endre verdiene i figuren.</p>
                    </div>
                    {figures.map((fig) => (
                        <FigureCard key={fig.id} figure={fig} inline />
                    ))}
                </section>
            )}
        </div>
    );

    if (!session.ready || (learner && !lesson && !error)) {
        return (
            <div className="mx-auto flex w-full max-w-[1500px] flex-col gap-2">
                {header}
                {session.ready && <p className={muted}>Henter …</p>}
            </div>
        );
    }
    if (learner && error) {
        return (
            <div className="mx-auto flex w-full max-w-[1500px] flex-col gap-2">
                {header}
                <ErrorCard text={error} onRetry={load} />
            </div>
        );
    }
    if (!curKey) {
        return (
            <div className="mx-auto flex w-full max-w-[1500px] flex-col gap-2">
                {header}
                <Markdown>{topic.rules_md}</Markdown>
                {extras}
            </div>
        );
    }

    const { station, index, kind } = flow.step(curKey);
    const bar = flow.bar(!!shown[`${flow.attempt(index).n}:${station.items[flow.pos(index)]?.key}`]);
    const barHidden = kind === "rule" || kind === "gate";
    const ruleCount = stations.filter((s) => !s.mixed).length;
    const hasMixed = stations.some((s) => s.mixed && s.id !== GATE);
    const kicker = station.mixed ? `Til slutt · ${LABELS[kind][0]}` : `Regel ${index + 1} av ${ruleCount} · ${LABELS[kind][0]}`;

    return (
        <div className={cn("mx-auto flex w-full max-w-[1500px] flex-col gap-2", !barHidden && "pb-36 lg:pb-28")}>
            {header}
            <p className={cn("mb-3", muted)}>
                {ruleCount === 1 ? "Én regel." : `${ruleCount} regler.`} For hver regel:{" "}
                {stations.some((s) => s.steps.includes("video")) && "se videoen hvis det finnes en, "}les regelen{lesson ? " og øv" : ""}.
                {hasMixed && " Til slutt en blandet runde."}
            </p>
            <div className="grid grid-cols-1 items-start gap-6 lg:grid-cols-[300px_minmax(0,1fr)] xl:grid-cols-[320px_minmax(0,1fr)]">
                <Rail flow={flow} counted={!!lesson} onGo={(to) => act({ t: "go", to })} />
                <section aria-labelledby="step-heading" className="flex min-w-0 flex-col gap-4 rounded-lg border border-stone-200 bg-white p-4 dark:border-stone-800 dark:bg-stone-950 sm:p-6 xl:rounded-xl xl:p-9">
                    <Strip flow={flow} counted={!!lesson} onGo={(to) => act({ t: "go", to })} />
                    <div>
                        <p className={cn("text-sm", muted)}>{kicker}</p>
                        <h2 id="step-heading" ref={heading} tabIndex={-1} className="scroll-mt-24 text-[clamp(24px,3vw,32px)] font-semibold leading-tight focus:outline-none md:scroll-mt-10">
                            <Txt s={station.name} />
                        </h2>
                    </div>
                    {kind === "video" && (
                        <VideoStep
                            key={station.id}
                            rule={topic.rules.find((r) => r.id === station.id)!}
                            seen={flow.st(curKey) === "done"}
                            note={flow.back() ? "Etterpå går du tilbake til øvingen." : flow.nextOf(curKey) ? "Etterpå går du videre til neste steg." : flow.missing().some((k) => k !== curKey) ? "Etterpå venter øvingen på at foresatt bekrefter kontoen." : "Etterpå er leksjonen fullført."}
                            onEnded={() => finishStep("done")}
                            onMark={() => finishStep("done")}
                            playerRef={player}
                            boxRef={playerBox}
                            end={end && <EndCard flow={flow} next={end.next} home={opts.home} onGo={act} onStay={() => (setEnd(null), heading.current?.focus())} />}
                        />
                    )}
                    {kind === "rule" && (
                        <RuleStep
                            md={bulletItems(topic.rules_md)[topic.rules.findIndex((r) => r.id === station.id)]}
                            bar={bar}
                            onAct={act}
                            video={station.steps.includes("video") ? (flow.st(`${station.id}:video`) === "done" ? "Vil du se videoen igjen?" : "Vil du se videoen?") : null}
                            onVideo={() => act({ t: "go", to: `${station.id}:video` })}
                        />
                    )}
                    {kind === "gate" && <Gate what="øve med svarsjekk" />}
                    {kind === "practice" &&
                        (pending ? (
                            <Card className="items-start bg-stone-50 dark:bg-stone-900">
                                <Lock className="size-5" aria-hidden />
                                <h3 className="text-lg font-semibold">Venter på samtykke fra foresatt</h3>
                                <p className="text-stone-600 dark:text-stone-400">Du kan se videoer og lese reglene nå. Øving med lagret fremgang åpner når foresatt har bekreftet.</p>
                            </Card>
                        ) : (
                            <PracticeStep
                                flow={flow}
                                station={station}
                                index={index}
                                info={info}
                                shown={shown}
                                onShow={(k) => setShown((o) => ({ ...o, [k]: true }))}
                                onResult={addRow}
                                onRate={addRating}
                                onAct={act}
                            />
                        ))}
                </section>
            </div>
            {extras}
            {!barHidden && <BottomBar bar={bar} onAct={act} />}
        </div>
    );
}

// --- rail (desktop) and strip (phone) ------------------------------------------------------

function chipLabel(s: Station, k: StepKind) {
    return k === "practice" ? `Øv (${s.items.length})` : LABELS[k][0];
}

function Rail({ flow, counted, onGo }: { flow: Flow; counted: boolean; onGo: (to: string) => void }) {
    const c = flow.counts();
    const cur = flow.cur();
    return (
        <aside aria-label="Løypa" className="sticky top-4 hidden flex-col gap-1 rounded-lg border border-stone-200 bg-white p-4 dark:border-stone-800 dark:bg-stone-950 lg:flex xl:rounded-xl">
            <h2 className="px-0.5 text-[15px] font-semibold">Løypa</h2>
            {counted && (
                <>
                    <div className="my-2">
                        <Bar pct={(100 * c.done) / c.total} label={`${c.done} av ${c.total} steg fullført`} />
                    </div>
                    <p className={cn("mb-2 text-[13px]", muted)}>
                        {c.done} av {c.total} steg fullført{c.skipped ? `, ${c.skipped} hoppet over` : ""}
                    </p>
                </>
            )}
            <ol className="flex flex-col">
                {flow.stations.map((s, i) => {
                    const full = s.steps.every((k) => flow.st(`${s.id}:${k}`) === "done");
                    const here = flow.step(cur).index === i;
                    return (
                        <li key={s.id} className={cn("relative rounded-lg py-2.5 pl-11 pr-1.5", here && "bg-stone-100 dark:bg-stone-900")}>
                            {i < flow.stations.length - 1 && <span aria-hidden className="absolute bottom-[-12px] left-[19px] top-[34px] w-0.5 bg-stone-200 dark:bg-stone-800" />}
                            <span
                                aria-hidden
                                className={cn(
                                    "absolute left-2 top-[11px] grid size-6 place-items-center rounded-full border-2 bg-white text-[13px] font-bold dark:bg-stone-950",
                                    full ? "border-yellow-400 bg-yellow-400 text-yellow-950 dark:bg-yellow-400" : here ? "border-stone-900 dark:border-stone-100" : "border-stone-200 dark:border-stone-700",
                                )}
                            >
                                {full ? <Check className="size-3.5" /> : s.mixed ? "" : i + 1}
                            </span>
                            <span className="mb-1.5 block text-[15px] font-bold leading-snug">
                                <Txt s={s.name} />
                            </span>
                            <div className="flex flex-wrap gap-1.5">
                                {s.steps.map((k) => {
                                    const key = `${s.id}:${k}`;
                                    const d = flow.st(key);
                                    const now = key === cur;
                                    const Icon = d === "done" ? Check : ICON[k];
                                    return (
                                        <button
                                            key={k}
                                            type="button"
                                            onClick={() => onGo(key)}
                                            aria-current={now ? "step" : undefined}
                                            // Starts with the visible text («Se video · hoppet over»), so voice control finds it (WCAG 2.5.3).
                                            aria-label={`${chipLabel(s, k)}${flow.chipNote(i, k)}${chipLabel(s, k) === s.name ? "" : `: ${s.name.replace(/\$/g, "")}`}${d === "done" ? ", fullført" : ""}`}
                                            className={cn(
                                                "inline-flex min-h-9 items-center gap-1.5 rounded-full border px-2.5 text-[13px]",
                                                d === "done" ? "border-yellow-400 bg-yellow-400 font-bold text-yellow-950" : "border-stone-200 bg-white dark:border-stone-700 dark:bg-stone-950",
                                                d === "skip" && "border-dashed text-stone-600 dark:text-stone-400",
                                                now && "border-stone-900 font-bold dark:border-stone-100",
                                            )}
                                        >
                                            <Icon className="size-3.5" aria-hidden />
                                            {chipLabel(s, k)}
                                            {flow.chipNote(i, k)}
                                        </button>
                                    );
                                })}
                            </div>
                        </li>
                    );
                })}
            </ol>
        </aside>
    );
}

function Strip({ flow, counted, onGo }: { flow: Flow; counted: boolean; onGo: (to: string) => void }) {
    const c = flow.counts();
    const cur = flow.cur();
    const { kind } = flow.step(cur);
    const left = flow.missing().length;
    return (
        <div className="lg:hidden">
            <p role="status" className="mb-1.5 text-[13px] font-bold">
                {!counted
                    ? LABELS[kind][1]
                    : !left
                      ? `Alle ${c.total} steg fullført`
                      : `Steg ${c.cur} av ${c.total} · ${LABELS[kind][1]} · ${c.total - left} fullført${c.skipped ? ` · ${c.skipped} hoppet over` : ""}`}
            </p>
            <div className="flex gap-1">
                {flow.all.map((key) => {
                    const d = flow.st(key);
                    const now = key === cur;
                    const { index, kind: k } = flow.step(key);
                    const note = d === "done" ? ", fullført" : d === "skip" ? ", hoppet over" : k === "practice" ? flow.chipNote(index, k).replace(" · ", ", ") : "";
                    return (
                        <button key={key} type="button" onClick={() => onGo(key)} aria-current={now ? "step" : undefined} aria-label={`${flow.name(key).replace(/\$/g, "")}${note}`} className="flex min-h-11 flex-1 items-center">
                            <i
                                className={cn(
                                    "block h-1.5 w-full rounded-full",
                                    now ? "bg-stone-900 dark:bg-stone-100" : d === "done" ? "bg-yellow-400" : "bg-stone-200 dark:bg-stone-800",
                                    d === "skip" && !now && "bg-[repeating-linear-gradient(90deg,theme(colors.stone.300)_0_4px,transparent_4px_7px)] bg-transparent dark:bg-[repeating-linear-gradient(90deg,theme(colors.stone.700)_0_4px,transparent_4px_7px)]",
                                )}
                            />
                        </button>
                    );
                })}
            </div>
        </div>
    );
}

// --- bottom bar ----------------------------------------------------------------------------

/** Below lg one clamped text block («Du er her · …») over the buttons, so a long name never squeezes them; from lg one row. */
function BarText({ bar }: { bar: BarModel }) {
    return (
        <div className={cn("min-w-0 text-sm max-lg:line-clamp-2 lg:flex-1", muted)}>
            {bar.lead}
            {bar.lead && bar.bold && <span className="lg:hidden"> · </span>}
            {bar.bold && (
                <b className="text-stone-900 dark:text-stone-50 lg:block lg:text-base">
                    <Txt s={bar.bold} />
                </b>
            )}
        </div>
    );
}

function BottomBar({ bar, onAct }: { bar: BarModel; onAct: (a: Action) => void }) {
    // md:left-[250px]: from md the site sidebar is a static 250 px column (components/ui/sidebar.tsx).
    return (
        <div className="fixed bottom-0 left-0 right-0 z-30 border-t border-stone-200 bg-white px-4 py-2.5 dark:border-stone-800 dark:bg-stone-950 sm:px-6 md:left-[250px] lg:py-3 xl:px-[clamp(32px,5vw,96px)]">
            <div className="mx-auto flex max-w-[1500px] flex-col gap-1 lg:flex-row lg:items-center lg:gap-3">
                <BarText bar={bar} />
                <div className="flex items-center justify-between gap-3 lg:shrink-0">
                    {bar.skip && (
                        <Button variant="link" className="h-11 shrink-0 px-0 text-sm text-stone-600 dark:text-stone-400 lg:px-2" onClick={() => onAct(bar.skip!.action)}>
                            {bar.skip.label}
                        </Button>
                    )}
                    <Button
                        variant="secondary"
                        className={cn(
                            "ml-auto h-auto min-h-11 whitespace-normal rounded-full px-5 py-2 font-bold leading-tight",
                            YELLOW,
                            // A disabled bar button says what to do next, so it must stay readable.
                            "disabled:bg-stone-100 disabled:text-stone-700 disabled:opacity-100 dark:disabled:bg-stone-800 dark:disabled:text-stone-300",
                        )}
                        disabled={bar.act.disabled}
                        onClick={() => onAct(bar.act.action)}
                    >
                        {bar.act.label}
                    </Button>
                </div>
            </div>
        </div>
    );
}

// --- steps ---------------------------------------------------------------------------------

function RuleStep({ md, bar, onAct, video, onVideo }: { md?: { head: string; body: string[] }; bar: BarModel; onAct: (a: Action) => void; video: string | null; onVideo: () => void }) {
    const next = bar.lead === "Du er her" ? "" : [bar.lead, bar.bold].filter(Boolean).join(" · ");
    // Nothing to do here (locked, waiting for consent): text only, no dead button.
    const idle = bar.act.disabled && !bar.act.action;
    return (
        <>
            {md && (
                <div className="flex flex-col gap-2 text-[17px]">
                    <Markdown className="font-medium">{md.head}</Markdown>
                    {md.body.join("\n").trim() && <Markdown className="text-stone-800 dark:text-stone-200">{md.body.join("\n")}</Markdown>}
                </div>
            )}
            <div className="mt-5 flex flex-wrap items-center gap-x-4 gap-y-2">
                {!idle && (
                    <Button variant="secondary" className={cn(TAP, "h-auto min-h-11 max-w-full whitespace-normal rounded-full py-2 font-bold leading-tight", YELLOW)} onClick={() => onAct(bar.act.action)}>
                        {bar.act.label}
                    </Button>
                )}
                {next && (
                    <p className={cn("text-sm", muted)}>
                        <Txt s={next} />
                    </p>
                )}
            </div>
            {video && (
                <p className={cn("text-sm", muted)}>
                    {video}{" "}
                    <Button variant="link" className="h-11 px-2 text-sm text-stone-600 dark:text-stone-400" onClick={onVideo}>
                        Se videoen
                    </Button>
                </p>
            )}
        </>
    );
}

type YTPlayer = { playVideo?: () => void };
type YTApi = { Player: new (el: HTMLIFrameElement, o: object) => YTPlayer; PlayerState: { ENDED: number } };
declare global {
    interface Window {
        YT?: YTApi;
        onYouTubeIframeAPIReady?: () => void;
    }
}
let ytApi: Promise<YTApi> | null = null;
/** Loads https://www.youtube.com/iframe_api once, the first time a video step mounts. */
function loadYT(): Promise<YTApi> {
    if (window.YT?.Player) return Promise.resolve(window.YT);
    return (ytApi ??= new Promise((resolve) => {
        const prev = window.onYouTubeIframeAPIReady;
        window.onYouTubeIframeAPIReady = () => {
            prev?.();
            resolve(window.YT!);
        };
        const s = document.createElement("script");
        s.src = "https://www.youtube.com/iframe_api";
        s.async = true;
        document.head.appendChild(s);
    }));
}

function VideoStep({ rule, seen, note, onEnded, onMark, playerRef, boxRef, end }: {
    rule: RuleItem;
    seen: boolean;
    note: string;
    onEnded: () => void;
    onMark: () => void;
    playerRef: React.MutableRefObject<{ play: () => void } | null>;
    boxRef: React.RefObject<HTMLDivElement>;
    end: React.ReactNode;
}) {
    const y = parseYoutube(rule.video_url ?? "")!;
    const src = useMemo(() => embedUrl(y.id, y.start), [y.id, y.start]);
    const frame = useRef<HTMLIFrameElement>(null);
    const ended = useRef(onEnded);
    ended.current = onEnded;
    useEffect(() => {
        let live = true;
        loadYT().then((YT) => {
            if (!live || !frame.current) return;
            const p = new YT.Player(frame.current, {
                host: "https://www.youtube-nocookie.com",
                events: { onStateChange: (e: { data: number }) => live && e.data === YT.PlayerState.ENDED && ended.current() },
            });
            playerRef.current = { play: () => p.playVideo?.() };
        });
        // No player.destroy(): it removes the iframe React owns. The iframe goes with the component.
        return () => {
            live = false;
            playerRef.current = null;
        };
    }, [src, playerRef]);
    return (
        <>
            <div ref={boxRef} className="relative">
                <div className="aspect-video overflow-hidden rounded-xl bg-stone-900">
                    <iframe ref={frame} src={src} title={`Video: ${rule.label}`} className="size-full" allow="accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture" allowFullScreen />
                </div>
                {end}
            </div>
            <div className={cn("flex flex-wrap items-center gap-x-3 gap-y-1 text-sm", muted)}>
                {seen ? (
                    <span>
                        <b className="text-green-700 dark:text-green-400">Sett ✓</b> Trykk på avspilling for å se den igjen.
                    </span>
                ) : (
                    <>
                        <span>Videoen markeres som sett når den er spilt ferdig. {note}</span>
                        <Button variant="link" className="h-11 px-0 text-sm text-stone-600 dark:text-stone-400" onClick={onMark}>
                            Marker videoen som sett
                        </Button>
                    </>
                )}
            </div>
        </>
    );
}

function EndCard({ flow, next, home, onGo, onStay }: { flow: Flow; next: string | null; home: string; onGo: (a: Action) => void; onStay: () => void }) {
    const [left, setLeft] = useState(5);
    const btn = useRef<HTMLButtonElement>(null);
    const go = useRef(() => {});
    go.current = () => onGo(next ? { t: "go", to: next } : { t: "home" });
    const card = useRef<HTMLDivElement>(null);
    // Below sm the card sits under the video; centre it so the sticky bar doesn't hide its buttons.
    useEffect(() => {
        btn.current?.focus({ preventScroll: true });
        card.current?.scrollIntoView({ block: "center", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
    }, []);
    useEffect(() => {
        if (!next) return;
        const t = setInterval(() => setLeft((n) => n - 1), 1000);
        return () => clearInterval(t);
    }, [next]);
    useEffect(() => {
        if (next && left <= 0) go.current();
    }, [left, next]);
    const back = flow.back();
    const box = "rounded-xl bg-stone-950 p-5 text-center text-stone-50 max-sm:mt-2.5 sm:absolute sm:inset-0 sm:grid sm:place-items-center";
    if (!next && flow.missing().length)
        // Locked (waiting for consent): practice is left, so this isn't the end of the lesson.
        return (
            <div ref={card} className={box} role="status">
                <div className="flex flex-col items-center gap-3">
                    <h3 className="text-[clamp(19px,2.6vw,28px)] font-bold">Du har sett videoen</h3>
                    <p className="text-stone-300">Øvingen åpner når foresatt har bekreftet kontoen.</p>
                    <Button ref={btn} variant="secondary" className={cn(TAP, "rounded-full font-bold", YELLOW)} onClick={onStay}>
                        Lukk
                    </Button>
                </div>
            </div>
        );
    if (!next)
        return (
            <div ref={card} className={box} role="status">
                <div className="flex flex-col items-center gap-3">
                    <h3 className="text-[clamp(19px,2.6vw,28px)] font-bold">Leksjonen er fullført</h3>
                    <p className="text-stone-300">Du har gjort alle stegene.</p>
                    <Button ref={btn} variant="secondary" className={cn(TAP, "rounded-full font-bold", YELLOW)} onClick={() => go.current()}>
                        {home}
                    </Button>
                </div>
            </div>
        );
    return (
        <div ref={card} className={box} role="status">
            <div className="flex flex-col items-center gap-3">
                <h3 className="text-[clamp(19px,2.6vw,28px)] font-bold">Videoen er markert som sett</h3>
                <p className="text-stone-300">
                    {back ? "Tilbake til: " : "Neste: "}
                    <b>
                        <Txt s={back ? back.text : flow.name(next)} />
                    </b>
                </p>
                <p className="font-bold text-yellow-400">
                    {back ? "Går tilbake" : "Går videre"} om {Math.max(left, 0)} s
                </p>
                <div className="flex flex-wrap justify-center gap-2">
                    <Button ref={btn} variant="secondary" className={cn(TAP, "rounded-full font-bold", YELLOW)} onClick={() => go.current()}>
                        {back ? "Tilbake nå" : "Gå videre nå"}
                    </Button>
                    <Button variant="outline" className={cn(TAP, "rounded-full border-stone-600 bg-transparent text-stone-50 hover:bg-stone-800 hover:text-stone-50")} onClick={onStay}>
                        Bli her
                    </Button>
                </div>
            </div>
        </div>
    );
}

const DOT: Record<string, string> = {
    r: "bg-green-600",
    w: "bg-red-600",
    s: "bg-[repeating-linear-gradient(90deg,theme(colors.stone.300)_0_4px,transparent_4px_7px)] dark:bg-[repeating-linear-gradient(90deg,theme(colors.stone.700)_0_4px,transparent_4px_7px)]",
    c: "bg-stone-900 dark:bg-stone-100",
    "": "bg-stone-200 dark:bg-stone-800",
};

function PracticeStep({ flow, station, index, info, shown, onShow, onResult, onRate, onAct }: {
    flow: Flow;
    station: Station;
    index: number;
    info: Record<string, Info>;
    shown: Record<string, boolean>;
    onShow: (k: string) => void;
    onResult: (key: string, row: ResultRow, info: Info) => void;
    onRate: (key: string, r: RatingRow) => void;
    onAct: (a: Action) => void;
}) {
    const p = flow.pos(index);
    const n = flow.attempt(index).n;
    const dots = (
        <div className="flex flex-wrap gap-1.5" aria-hidden>
            {flow.dots(index).map((d, j) => (
                <i key={j} className={cn("block h-1.5 w-7 rounded-full", DOT[d])} />
            ))}
        </div>
    );
    if (p >= station.items.length) {
        const r = flow.result();
        return (
            <>
                {dots}
                <p role="status" className="text-[17px] font-bold">
                    {r.headline}
                </p>
                <p className={cn("text-sm", muted)}>{r.missed.length ? `Ikke riktig eller hoppet over: ${r.missed.join(", ")}.` : "Alt riktig."}</p>
                <div className="flex flex-wrap items-center gap-2.5">
                    {r.primary && (
                        <Button variant="secondary" className={cn("h-auto min-h-11 whitespace-normal rounded-full px-5 py-2 font-bold", YELLOW)} onClick={() => onAct(r.primary!.action)}>
                            <Txt s={r.primary.label} />
                        </Button>
                    )}
                    <Button variant={r.again.primary ? "secondary" : "outline"} className={cn(TAP, "rounded-full font-bold", r.again.primary && YELLOW)} onClick={() => onAct({ t: "retry" })}>
                        {r.again.label}
                    </Button>
                </div>
            </>
        );
    }
    const it: Item = station.items[p];
    const state = flow.item(index, it);
    const src = it.type === "task" ? it.task.source : null;
    const done = state.finished || flow.isSkipped(index, it);
    const showKey = `${n}:${it.key}`;
    return (
        <>
            {dots}
            <p className="text-[15px]">
                <b>{label(it)}</b>
                {src && (
                    <>
                        {" · "}
                        <a href={`${src.pdf_url}#page=${src.pdf_page}`} target="_blank" rel="noopener noreferrer" className="underline underline-offset-[3px]">
                            Bygget på {src.exam}, del {src.part}, oppgave {src.task}
                            <span aria-hidden> ↗</span>
                            <span className="sr-only"> (åpnes i ny fane)</span>
                        </a>
                    </>
                )}
                <span className={cn("text-sm", muted)}>
                    {" "}
                    · {p + 1} av {station.items.length}
                </span>
            </p>
            {it.type === "mc" ? (
                <McItem key={showKey} q={it.q} state={state} info={info[it.key] ?? {}} onResult={(row, inf) => onResult(it.key, row, inf)} />
            ) : it.self ? (
                <SelfItem key={showKey} task={it.task} part={it.part} state={state} info={info[it.key] ?? {}} shown={!!shown[showKey]} onShow={() => onShow(showKey)} onRate={(r) => onRate(it.key, r)} />
            ) : (
                <TaskItem key={showKey} task={it.task} part={it.part} state={state} info={info[it.key] ?? {}} onResult={(row, inf) => onResult(it.key, row, inf)} onRate={(r) => onRate(it.key, r)} />
            )}
            {done && (
                <div>
                    <Button variant="secondary" className={cn(TAP, "rounded-full font-bold", YELLOW)} onClick={() => onAct({ t: "next" })}>
                        {p + 1 < station.items.length ? "Neste oppgave" : "Se resultatet"}
                    </Button>
                </div>
            )}
        </>
    );
}

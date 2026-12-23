"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { Clock, Flag, Repeat } from "lucide-react";

import { Button } from "@/components/ui/button";
import { Checkbox } from "@/components/ui/checkbox";
import { Label } from "@/components/ui/label";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { Markdown } from "@/components/pensum/Markdown";
import { sourceLine } from "@/components/pensum/TaskBits";
import { AnswerInputs, Vals, checkable, fetchSolution, isEmpty, toAnswer } from "@/components/kurs/TaskPanel";
import { Card, Crumbs, DARK, ErrorCard, Gate, TAP, muted, useKursSession } from "@/components/kurs/ui";
import { clock, kursApi, kursErrorText, lessonHref, shortName } from "@/lib/kurs";
import { cn } from "@/lib/utils";
import type { AnswerStatus, KursPart } from "@/types/kurs";
import type { ExamSource } from "@/types/pensum";

const SET_SIZE = 6;
const MAX_TOPICS = 8;

type Item = { ref: string; part: KursPart; source: ExamSource | null; topicRef: string; topicTitle: string };
type Result = { status: AnswerStatus | "empty" | "error"; solution: string | null };

const shuffle = <T,>(xs: T[]) => xs.map((x) => [Math.random(), x] as const).sort((a, b) => a[0] - b[0]).map(([, x]) => x);

const RESULT: Record<Result["status"], [string, string]> = {
    correct: ["Riktig", "border-green-300 bg-green-50 text-green-800 dark:border-green-800 dark:bg-green-950 dark:text-green-300"],
    wrong: ["Feil", "border-red-300 bg-red-50 text-red-700 dark:border-red-900 dark:bg-red-950 dark:text-red-300"],
    empty: ["Ikke besvart", "border-red-300 bg-red-50 text-red-700 dark:border-red-900 dark:bg-red-950 dark:text-red-300"],
    unchecked: ["Kunne ikke sjekkes", "border-yellow-300 bg-yellow-50 text-amber-800 dark:border-yellow-900 dark:bg-yellow-950/50 dark:text-yellow-300"],
    error: ["Ikke sjekket (feil)", "border-yellow-300 bg-yellow-50 text-amber-800 dark:border-yellow-900 dark:bg-yellow-950/50 dark:text-yellow-300"],
};

export function ExamView({ subject, part, topics }: { subject: { id: string; name: string }; part: "1" | "2"; topics: { ref: string; title: string }[] }) {
    const session = useKursSession();
    const name = shortName(subject.name);
    const [phase, setPhase] = useState<"start" | "loading" | "run" | "done">("start");
    const [timer, setTimer] = useState(true);
    const [mins, setMins] = useState(30);
    const [items, setItems] = useState<Item[]>([]);
    const [cur, setCur] = useState(0);
    const [vals, setVals] = useState<Record<number, Vals>>({});
    const [flags, setFlags] = useState<Record<number, boolean>>({});
    const [started, setStarted] = useState(0);
    const [now, setNow] = useState(0);
    const [used, setUsed] = useState<number | null>(null);
    const [results, setResults] = useState<Result[]>([]);
    const [open, setOpen] = useState<Record<number, boolean>>({});
    const [error, setError] = useState<string | null>(null);

    const left = started + mins * 60_000 - now;

    async function start() {
        setPhase("loading");
        setError(null);
        try {
            // «Fra temaene du har jobbet med»: started topics first; with none, the course's first topics.
            const course = await kursApi.course(subject.id);
            const startedRefs = topics.filter((t) => course.topics[t.ref]?.mastery != null);
            const pool = (startedRefs.length ? shuffle(startedRefs) : topics).slice(0, MAX_TOPICS);
            const lessons = await Promise.all(pool.map((t) => kursApi.lesson(...(t.ref.split("/") as [string, string, string]))));
            const found = lessons.flatMap((l, i) =>
                l.tasks
                    .filter((t) => t.kind === "eksamen" && t.source?.part === part)
                    .flatMap((t) =>
                        t.parts
                            .filter((p) => checkable(p) && !(part === "2" && p.digital_tool))
                            .map((p) => ({ ref: t.ref, part: p, source: t.source, topicRef: pool[i].ref, topicTitle: pool[i].title })),
                    ),
            );
            const set = shuffle(found).slice(0, SET_SIZE);
            if (!set.length) {
                setError(`Fant ingen eksamensoppgaver for Del ${part} i temaene dine ennå.`);
                setPhase("start");
                return;
            }
            setItems(set);
            setVals({});
            setFlags({});
            setCur(0);
            setStarted(Date.now());
            setNow(Date.now());
            setPhase("run");
        } catch (e) {
            setError(kursErrorText(e));
            setPhase("start");
        }
    }

    async function submit() {
        if (phase !== "run") return;
        setUsed(Date.now() - started);
        setPhase("loading");
        const res = await Promise.all(
            items.map(async (it, i): Promise<Result> => {
                const v = vals[i] ?? [];
                if (isEmpty(it.part, v) && v.flat().every((x) => !x.trim())) return { status: "empty", solution: null };
                try {
                    const r = await kursApi.answer({ ref: it.ref, part: it.part.label, kind: "svar", answer: toAnswer(it.part, v) });
                    return { status: r.status, solution: r.solution_md ?? null };
                } catch {
                    return { status: "error", solution: null };
                }
            }),
        );
        setResults(res);
        setOpen({});
        setPhase("done");
        window.scrollTo({ top: 0 });
    }

    useEffect(() => {
        if (phase !== "run" || !timer) return;
        const id = setInterval(() => setNow(Date.now()), 1000);
        return () => clearInterval(id);
    }, [phase, timer]);
    useEffect(() => {
        if (phase === "run" && timer && now && left <= 0) submit(); // time is up: the set is handed in
        // eslint-disable-next-line react-hooks/exhaustive-deps
    }, [now]);

    async function toggleSolution(i: number) {
        const show = !open[i];
        setOpen((o) => ({ ...o, [i]: show }));
        if (show && results[i].solution === null) {
            const sol = await fetchSolution(items[i].ref, items[i].part.label).catch(() => "Kunne ikke hente løsningsforslaget.");
            setResults((rs) => rs.map((r, k) => (k === i ? { ...r, solution: sol } : r)));
        }
    }

    const crumbs = <Crumbs items={[{ label: "Kurs", href: "/kurs" }, { label: name, href: `/kurs/${subject.id}` }, { label: "Eksamenstrening" }]} />;
    const answered = (i: number) => (vals[i] ?? []).flat().some((x) => x.trim());

    if (!session.ready) return crumbs;
    if (!session.learner) return <>{crumbs}<div className="mx-auto w-full max-w-[760px]"><Gate what="trene til eksamen" /></div></>;

    if (phase === "start" || phase === "loading") {
        return (
            <>
                {crumbs}
                <div className="mx-auto flex w-full max-w-[760px] flex-col gap-4 xl:gap-5">
                    <h1 className="text-[clamp(26px,5vw,40px)] font-semibold tracking-tight">
                        {phase === "loading" && used !== null ? "Sjekker svarene …" : `Eksamenstrening ${name} – Del ${part}`}
                    </h1>
                    <p className={muted}>
                        Opptil {SET_SIZE} oppgaver {part === "1" ? "uten hjelpemidler" : "som du regner for hånd"}, fra temaene du har jobbet med. Svarene
                        sjekkes når du leverer.
                    </p>
                    <Card>
                        <div className="flex items-start gap-3">
                            <Checkbox id="ex-timer" className="mt-0.5 size-[22px]" checked={timer} onCheckedChange={(v) => setTimer(v === true)} />
                            <Label htmlFor="ex-timer" className="flex cursor-pointer flex-col gap-0.5 text-[15px]">
                                <b>Bruk tidtaker</b>
                                <span className={cn("text-sm font-normal", muted)}>Du kan levere før tiden er ute. Når tiden er ute, leveres settet.</span>
                            </Label>
                        </div>
                        {timer && (
                            <div className="flex flex-col gap-1.5">
                                <Label htmlFor="ex-mins" className="font-semibold">
                                    Tid
                                </Label>
                                <Select value={String(mins)} onValueChange={(v) => setMins(Number(v))}>
                                    <SelectTrigger id="ex-mins" className="h-11 text-base">
                                        <SelectValue />
                                    </SelectTrigger>
                                    <SelectContent>
                                        <SelectItem value="30">30 min (passer for 6 oppgaver)</SelectItem>
                                        <SelectItem value="60">60 min</SelectItem>
                                        <SelectItem value="120">2 timer (som Del 1 på eksamen)</SelectItem>
                                    </SelectContent>
                                </Select>
                            </div>
                        )}
                    </Card>
                    {error && <ErrorCard text={error} />}
                    <div className="flex flex-wrap gap-2">
                        <Button variant="secondary" className={cn(TAP, "rounded-full", DARK)} onClick={start} disabled={phase === "loading"}>
                            {phase === "loading" ? "Henter oppgaver …" : `Start Del ${part}`}
                        </Button>
                        <Button asChild variant="outline" className={TAP}>
                            <Link href={`/kurs/${subject.id}`}>Avbryt</Link>
                        </Button>
                    </div>
                </div>
            </>
        );
    }

    if (phase === "run") {
        const it = items[cur];
        return (
            <>
                {crumbs}
                <div className="flex flex-wrap items-center justify-between gap-x-4 gap-y-2 rounded-lg border border-stone-200 bg-stone-50 px-4 py-3 dark:border-stone-800 dark:bg-stone-900 xl:px-6 xl:py-4">
                    <h1 className="text-base font-bold">
                        Del {part} · Oppgave {cur + 1} av {items.length}
                    </h1>
                    {timer ? (
                        <span className="inline-flex items-center gap-1.5 font-semibold tabular-nums" role="timer" aria-label="Tid igjen">
                            <Clock className="size-[18px]" aria-hidden />
                            {clock(Math.max(0, left) / 1000)}
                        </span>
                    ) : (
                        <span className={cn("text-sm", muted)}>Uten tidtaker</span>
                    )}
                    <Button variant="secondary" size="sm" className={cn("h-11 rounded-full px-4", DARK)} onClick={submit}>
                        Lever
                    </Button>
                </div>
                <div role="group" aria-label="Oppgaver i settet" className="flex flex-wrap gap-1.5">
                    {items.map((_, i) => (
                        <button
                            key={i}
                            type="button"
                            onClick={() => setCur(i)}
                            aria-current={i === cur ? "true" : undefined}
                            aria-label={`Oppgave ${i + 1}${answered(i) ? ", besvart" : ""}${flags[i] ? ", merket" : ""}`}
                            className={cn(
                                "min-h-11 min-w-11 rounded-lg border px-2.5 text-sm",
                                i === cur
                                    ? "border-stone-900 bg-stone-900 text-stone-50 dark:border-stone-50 dark:bg-stone-50 dark:text-stone-900"
                                    : answered(i)
                                      ? "border-yellow-600 bg-yellow-50 dark:bg-yellow-950/40"
                                      : "border-stone-300 bg-white dark:border-stone-700 dark:bg-stone-950",
                                flags[i] && "border-dashed border-amber-800 dark:border-amber-300",
                            )}
                        >
                            {i + 1}
                            {flags[i] && " (merket)"}
                        </button>
                    ))}
                </div>
                <Card>
                    <div className={cn("flex flex-wrap gap-x-2 text-sm", muted)}>
                        <b className="text-stone-900 dark:text-stone-50">Oppgave {cur + 1}</b>
                        {it.source && (
                            <>
                                <span>·</span>
                                <span>{sourceLine(it.source)}</span>
                            </>
                        )}
                    </div>
                    <Markdown className="text-lg">{it.part.prompt_md}</Markdown>
                    <AnswerInputs id={`ex-${cur}`} part={it.part} vals={vals[cur] ?? []} onChange={(v) => setVals((o) => ({ ...o, [cur]: v }))} />
                    <p className={cn("text-sm", muted)}>Skriv bare sluttsvaret. Regn på papir ved siden av.</p>
                    <div className="flex flex-wrap items-center justify-between gap-2">
                        <Button variant="ghost" size="sm" className="h-11" aria-pressed={!!flags[cur]} onClick={() => setFlags((o) => ({ ...o, [cur]: !o[cur] }))}>
                            <Flag aria-hidden /> {flags[cur] ? "Merket" : "Merk for senere"}
                        </Button>
                        <span className="flex gap-2">
                            <Button variant="outline" className={TAP} disabled={cur === 0} onClick={() => setCur(cur - 1)}>
                                Forrige
                            </Button>
                            {cur < items.length - 1 ? (
                                <Button variant="secondary" className={cn(TAP, "rounded-full", DARK)} onClick={() => setCur(cur + 1)}>
                                    Neste
                                </Button>
                            ) : (
                                <Button variant="secondary" className={cn(TAP, "rounded-full", DARK)} onClick={submit}>
                                    Lever
                                </Button>
                            )}
                        </span>
                    </div>
                </Card>
                <p className={cn("text-sm", muted)}>
                    {items.filter((_, i) => answered(i)).length} av {items.length} besvart.
                </p>
            </>
        );
    }

    const ok = results.filter((r) => r.status === "correct").length;
    const weak = [...new Map(items.filter((_, i) => results[i].status !== "correct").map((it) => [it.topicRef, it])).values()];
    return (
        <>
            {crumbs}
            <div className="flex max-w-[860px] flex-col gap-4 xl:gap-5">
                <h1 className="text-[clamp(26px,5vw,40px)] font-semibold tracking-tight">Oppsummering – Del {part}</h1>
                <div className="flex flex-wrap gap-8">
                    <div>
                        <div className="text-[44px] font-semibold leading-none">
                            {ok} / {items.length}
                        </div>
                        <span className={muted}>riktige</span>
                    </div>
                    {used !== null && (
                        <div>
                            <div className="text-[44px] font-semibold leading-none">{clock(used / 1000)}</div>
                            <span className={muted}>brukt{timer ? ` av ${mins} min` : ""}</span>
                        </div>
                    )}
                </div>
                <Card className="p-0 sm:p-0 xl:p-0">
                    <Table>
                        <TableHeader>
                            <TableRow>
                                <TableHead>#</TableHead>
                                <TableHead>Oppgave</TableHead>
                                <TableHead>Ditt svar</TableHead>
                                <TableHead className="max-sm:hidden">Resultat</TableHead>
                            </TableRow>
                        </TableHeader>
                        <TableBody>
                            {items.map((it, i) => {
                                const [label, style] = RESULT[results[i].status];
                                return (
                                    <TableRow key={i} className="align-top">
                                        <TableCell>{i + 1}</TableCell>
                                        <TableCell className="min-w-[180px] whitespace-normal sm:min-w-[220px]">
                                            <span className={cn("mb-1 inline-flex whitespace-nowrap rounded-md border px-2 py-0.5 text-[13px] sm:hidden", style)}>{label}</span>
                                            <Markdown>{it.part.prompt_md}</Markdown>
                                            {open[i] && (
                                                <div className="mt-2 flex flex-col gap-1 rounded-lg bg-stone-50 p-3 dark:bg-stone-900">
                                                    <b>Løsningsforslag</b>
                                                    <Markdown>{results[i].solution ?? "Henter …"}</Markdown>
                                                </div>
                                            )}
                                            <button
                                                type="button"
                                                className="mt-1 min-h-11 text-sm text-amber-800 sm:min-h-6 underline underline-offset-2 dark:text-amber-300"
                                                aria-expanded={!!open[i]}
                                                onClick={() => toggleSolution(i)}
                                            >
                                                {open[i] ? "Skjul løsning" : "Vis løsning"}
                                            </button>
                                        </TableCell>
                                        <TableCell>{toAnswer(it.part, vals[i] ?? []).filter(Boolean).join("; ") || "–"}</TableCell>
                                        <TableCell className="max-sm:hidden">
                                            <span className={cn("inline-flex whitespace-nowrap rounded-md border px-2 py-0.5 text-[13px]", style)}>{label}</span>
                                        </TableCell>
                                    </TableRow>
                                );
                            })}
                        </TableBody>
                    </Table>
                </Card>
                {weak.length > 0 && (
                    <Card>
                        <h3 className="flex items-center gap-2 text-lg font-semibold">
                            <Repeat className="size-[18px]" aria-hidden /> Repeter
                        </h3>
                        <div className="flex flex-wrap gap-2">
                            {weak.map((w) => (
                                <Link
                                    key={w.topicRef}
                                    href={lessonHref(w.topicRef)}
                                    className="inline-flex min-h-11 items-center rounded-full border border-stone-300 bg-white px-3 text-sm dark:border-stone-700 dark:bg-stone-950"
                                >
                                    {w.topicTitle}
                                </Link>
                            ))}
                        </div>
                    </Card>
                )}
                <div className="flex flex-wrap gap-2">
                    <Button variant="secondary" className={cn(TAP, "rounded-full", DARK)} onClick={() => { setUsed(null); setPhase("start"); }}>
                        Nytt sett
                    </Button>
                    <Button asChild variant="outline" className={TAP}>
                        <Link href={`/kurs/${subject.id}`}>Tilbake til {name}</Link>
                    </Button>
                </div>
            </div>
        </>
    );
}

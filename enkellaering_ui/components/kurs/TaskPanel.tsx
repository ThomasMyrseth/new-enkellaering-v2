"use client";

import { Fragment, useEffect, useRef, useState } from "react";
import { CircleHelp } from "lucide-react";

import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Markdown } from "@/components/pensum/Markdown";
import { DARK, Feedback, TAP, YELLOW, muted } from "@/components/kurs/ui";
import { kursApi, kursErrorText } from "@/lib/kurs";
import { checkable, type ItemState } from "@/lib/kursFlow";
import { pensumApi } from "@/lib/pensum";
import { cn } from "@/lib/utils";
import type { AnswerSpec, KursPart, KursTask, RatingRow, ResultRow, SelfRating } from "@/types/kurs";

// --- shared with the exam page -------------------------------------------------------------

/** Values typed into a part: one list of boxes per answer line. */
export type Vals = string[][];

const boxes = (s: AnswerSpec) => (s.kind === "tekst" ? 0 : s.kind === "løsninger" ? Math.max(1, s.count ?? 1) : 1);
export { checkable };
export const isEmpty = (p: KursPart, v: Vals) => p.answers.some((a, j) => [...Array(boxes(a))].some((_, k) => !(v[j]?.[k] ?? "").trim()));
/** One string per answer line; a `løsninger` line's boxes are joined with "; ". */
/** The inverse of toAnswer: stored answer lines back into input boxes. */
const fromAnswer = (p: KursPart, lines: string[]): Vals => p.answers.map((a, j) => (a.kind === "tekst" ? [] : (lines[j] ?? "").split(";").map((x) => x.trim())));

export const toAnswer = (p: KursPart, v: Vals) =>
    p.answers.map((a, j) => (a.kind === "tekst" ? "" : (v[j] ?? []).slice(0, boxes(a)).map((x) => x.trim()).join("; ")));

export function AnswerInputs({ id, part, vals, onChange, onEnter, disabled }: {
    id: string; part: KursPart; vals: Vals; onChange: (v: Vals) => void; onEnter?: () => void; disabled?: boolean;
}) {
    const total = part.answers.reduce((n, a) => n + boxes(a), 0);
    let n = 0;
    return (
        <div className="flex flex-wrap items-center gap-x-3 gap-y-2">
            {part.answers.map((a, j) =>
                [...Array(boxes(a))].map((_, k) => {
                    n += 1;
                    const boxId = `${id}-${j}-${k}`;
                    const label = a.label ? `${a.label} =` : total === 1 ? "Svar" : a.kind === "løsninger" ? `Løsning ${k + 1}` : `Svar ${n}`;
                    return (
                        <Fragment key={boxId}>
                            {n > 1 && <span className={muted}>og</span>}
                            <span className="flex items-center gap-1.5">
                                <Label htmlFor={boxId} className="font-semibold">
                                    {label}
                                    {a.form === "faktorisert" && <span className={cn("font-normal", muted)}> (faktorisert)</span>}
                                </Label>
                                <Input
                                    id={boxId}
                                    inputMode={a.kind === "uttrykk" ? "text" : "decimal"}
                                    autoComplete="off"
                                    autoCapitalize="off"
                                    spellCheck={false}
                                    disabled={disabled}
                                    className={cn("h-11 text-base", a.kind === "uttrykk" ? "w-48" : "w-28")}
                                    value={vals[j]?.[k] ?? ""}
                                    onChange={(e) => {
                                        const next = part.answers.map((_, jj) => [...(vals[jj] ?? [])]);
                                        next[j][k] = e.target.value;
                                        onChange(next);
                                    }}
                                    onKeyDown={(e) => {
                                        if (e.key === "Enter" && onEnter) {
                                            e.preventDefault();
                                            onEnter();
                                        }
                                    }}
                                />
                            </span>
                        </Fragment>
                    );
                }),
            )}
        </div>
    );
}

/** The worked solution: from the answer response, else from the public Pensumhjelp task (it is public there anyway). */
export async function fetchSolution(ref: string, label: string): Promise<string> {
    const { task } = await pensumApi.task(ref);
    return task.parts.find((p) => p.label === label)?.solution_md ?? "";
}

// --- one long-answer part in the lesson flow ----------------------------------------------

/** What the answer (or the lesson, after a reload) told us about a part. */
export type PartInfo = { solution_md?: string };

const RATINGS: [SelfRating, string, string][] = [
    ["ok", "fikk-det-til", "Fikk det til"],
    ["partly", "delvis", "Delvis"],
    ["no", "ikke", "Fikk det ikke til"],
];

type ItemProps = {
    task: KursTask;
    part: KursPart;
    /** Rows and rating in this attempt. */
    state: ItemState;
    info: PartInfo;
    onResult: (row: ResultRow, info: PartInfo) => void;
    onRate: (rating: RatingRow) => void;
};

function Hint({ md }: { md: string }) {
    const [open, setOpen] = useState(false);
    if (!md) return null;
    return (
        <div className="flex flex-col gap-2">
            <div>
                <Button variant="outline" size="sm" className="h-11" aria-expanded={open} onClick={() => setOpen(!open)}>
                    <CircleHelp aria-hidden /> {open ? "Skjul hint" : "Vis hint"}
                </Button>
            </div>
            {open && (
                <div className="rounded-md bg-yellow-50 px-3 py-2.5 dark:bg-yellow-950/40 xl:px-4 xl:py-3.5">
                    <b>Hint:</b> <Markdown>{md}</Markdown>
                </div>
            )}
        </div>
    );
}

function Solution({ md }: { md: string | null }) {
    return (
        <div className="flex flex-col gap-2 rounded-lg bg-stone-50 px-3.5 py-3 dark:bg-stone-900 xl:px-5 xl:py-[18px]">
            <b>Løsningsforslag</b>
            {md === null ? <p className={muted}>Henter …</p> : <Markdown>{md || "Løsningsforslaget mangler for denne oppgaven."}</Markdown>}
        </div>
    );
}

/** The worked solution once earned: from the answer or the lesson, else the public task route. */
function useSolution(task: KursTask, part: KursPart, on: boolean, known?: string) {
    const [fetched, setFetched] = useState<string | null>(null);
    const [error, setError] = useState(false);
    useEffect(() => {
        if (!on || known !== undefined || fetched !== null) return;
        fetchSolution(task.ref, part.label).then(setFetched, () => setError(true));
    }, [on, known, fetched, task.ref, part.label]);
    return { md: known ?? fetched, error };
}

function Rating({ task, part, state, question, onRate }: Pick<ItemProps, "task" | "part" | "state" | "onRate"> & { question: string }) {
    const [error, setError] = useState<string | null>(null);
    const [busy, setBusy] = useState(false);
    async function rate(api: SelfRating, db: string) {
        setBusy(true);
        setError(null);
        try {
            await kursApi.selfRating(task.ref, part.label, api);
            onRate({ value: db, at: "" });
        } catch (e) {
            setError(kursErrorText(e));
        } finally {
            setBusy(false);
        }
    }
    return (
        <div className="flex flex-col gap-2">
            <b>{question}</b>
            <div role="group" aria-label="Vurder deg selv" className="flex flex-wrap gap-2">
                {RATINGS.map(([api, db, l]) => (
                    <button
                        key={api}
                        type="button"
                        aria-pressed={state.rating?.value === db}
                        disabled={busy}
                        onClick={() => rate(api, db)}
                        className={cn(
                            "inline-flex min-h-11 items-center rounded-full border px-4 text-sm font-semibold",
                            state.rating?.value === db ? "border-stone-900 bg-stone-900 text-stone-50 dark:border-stone-50 dark:bg-stone-50 dark:text-stone-900" : "border-stone-300 bg-white dark:border-stone-700 dark:bg-stone-950",
                        )}
                    >
                        {l}
                    </button>
                ))}
            </div>
            {error && <Feedback kind="unk" title="Noe gikk galt" body={error} />}
        </div>
    );
}

/** A part with a machine check: two tries (an unchanged answer doesn't use one), then the solution. */
export function TaskItem({ task, part, state, info, onResult, onRate }: ItemProps) {
    // After a reload, show what the learner typed last in this attempt.
    const prev = state.rows[0]?.answer;
    const [vals, setVals] = useState<Vals>(() => (prev ? fromAnswer(part, prev) : []));
    const [last, setLast] = useState<string | null>(() => (prev ? JSON.stringify(prev) : null));
    const [note, setNote] = useState<"empty" | "same" | null>(null);
    const [feedback, setFeedback] = useState("");
    const [busy, setBusy] = useState(false);
    const [error, setError] = useState<string | null>(null);
    const status = state.rows.find((r) => r.status !== "wrong")?.status ?? (state.tries ? "wrong" : null);
    const sol = useSolution(task, part, state.finished, info.solution_md);
    const id = `tk-${task.id}-${part.label.replace(/\W/g, "")}`;
    // The server's wrong-answer text starts «Ikke helt.» (answer_check.py); the title already says that.
    const tip = feedback.replace(/^Ikke helt\.\s*/, "").replace(/^Prøv igjen\.$/, "");

    async function check() {
        if (busy || state.finished) return;
        if (isEmpty(part, vals)) return setNote("empty");
        const answer = toAnswer(part, vals);
        if (JSON.stringify(answer) === last) return setNote("same");
        setBusy(true);
        setError(null);
        setNote(null);
        try {
            const r = await kursApi.answer({ ref: task.ref, part: part.label, kind: "svar", answer });
            setLast(JSON.stringify(answer));
            setFeedback(r.feedback ?? "");
            onResult({ status: r.status, at: "" }, { solution_md: r.solution_md });
        } catch (e) {
            setError(kursErrorText(e));
        } finally {
            setBusy(false);
        }
    }

    return (
        <div className="flex flex-col gap-3 xl:gap-4">
            <Markdown className="text-lg">{part.prompt_md}</Markdown>
            <div className="flex flex-wrap items-center gap-3">
                <AnswerInputs id={id} part={part} vals={vals} onChange={(v) => (setVals(v), setNote(null))} onEnter={check} disabled={state.finished} />
                <Button variant="secondary" className={cn(TAP, "rounded-full", DARK)} onClick={check} disabled={state.finished || busy}>
                    {busy ? "Sjekker …" : "Sjekk svar"}
                </Button>
            </div>
            {!state.finished && <p className={cn("text-sm", muted)}>Desimalkomma går fint: 0,5. Brøk: 1/2.</p>}
            {error && <Feedback kind="unk" title="Noe gikk galt" body={error} />}
            {note === "empty" && <Feedback kind="unk" title="Fyll inn svaret" body={isMulti(part) ? "Skriv inn alle svarene før du sjekker." : "Skriv inn svaret før du sjekker."} />}
            {!state.finished && status === "wrong" && (
                <Feedback kind="bad" title="Ikke riktig ennå." body={note === "same" ? "Endre svaret ditt, eller åpne hintet." : `${tip ? `${tip} ` : ""}Prøv én gang til, eller åpne hintet.`} />
            )}
            {!state.finished && note === "same" && status !== "wrong" && <Feedback kind="unk" title="Samme svar" body="Endre svaret ditt, eller åpne hintet." />}
            {!state.finished && <Hint md={part.hint_md} />}
            {state.finished && status === "correct" && <Feedback kind="ok" title="Riktig." body={`${feedback && !/^riktig[.!]?$/i.test(feedback.trim()) ? `${feedback} ` : ""}Sammenlign med løsningsforslaget:`} />}
            {state.finished && status === "unchecked" && (
                <Feedback kind="unk" title="Kunne ikke sjekkes" body={feedback || "Vi klarte ikke å lese svaret. Sammenlign med løsningsforslaget og vurder selv."} />
            )}
            {state.finished && status === "wrong" && <Feedback kind="bad" title="Ikke riktig." body="Du har prøvd to ganger. Se hvor det gikk galt:" />}
            {state.finished && <Solution md={sol.error ? "Kunne ikke hente løsningsforslaget." : sol.md} />}
            {state.finished && status !== "correct" && (
                <Rating task={task} part={part} state={state} onRate={onRate} question={status === "wrong" ? "Hvordan gikk det, når du ser løsningen?" : "Hvordan gikk det?"} />
            )}
        </div>
    );
}

/** A part with no machine check: «Vis løsningsforslag», then a rating that completes the item (not mastery). */
export function SelfItem({ task, part, state, shown, onShow, onRate }: Omit<ItemProps, "info" | "onResult"> & { info: PartInfo; shown: boolean; onShow: () => void }) {
    const open = shown || !!state.rating;
    const sol = useSolution(task, part, open, undefined);
    // The button unmounts on click; move focus to the solution so the keyboard user isn't dropped on <body>.
    const solRef = useRef<HTMLDivElement>(null);
    const clicked = useRef(false);
    useEffect(() => {
        if (open && clicked.current) solRef.current?.focus({ preventScroll: true });
        clicked.current = false;
    }, [open]);
    return (
        <div className="flex flex-col gap-3 xl:gap-4">
            <Markdown className="text-lg">{part.prompt_md}</Markdown>
            <p className={cn("text-sm", muted)}>Denne oppgaven skriver du på papir. Når du er ferdig, sammenligner du med løsningsforslaget.</p>
            <Hint md={part.hint_md} />
            {open ? (
                <div ref={solRef} tabIndex={-1} className="flex flex-col gap-3 outline-none xl:gap-4">
                    <Solution md={sol.error ? "Kunne ikke hente løsningsforslaget." : sol.md} />
                    <Rating task={task} part={part} state={state} onRate={onRate} question="Hvordan gikk det? Svaret ditt teller når du har valgt." />
                </div>
            ) : (
                <div>
                    <Button variant="secondary" className={cn(TAP, "rounded-full", YELLOW)} onClick={() => ((clicked.current = true), onShow())}>
                        Vis løsningsforslag
                    </Button>
                </div>
            )}
        </div>
    );
}

const isMulti = (p: KursPart) => p.answers.reduce((n, a) => n + boxes(a), 0) > 1;

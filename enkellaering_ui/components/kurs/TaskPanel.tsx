"use client";

import { Fragment, useEffect, useState } from "react";
import { CircleHelp, Lock, Video } from "lucide-react";

import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Markdown } from "@/components/pensum/Markdown";
import { sourceLine } from "@/components/pensum/TaskBits";
import { Card, DARK, Feedback, TAP, YELLOW, muted } from "@/components/kurs/ui";
import type { LessonVideo } from "@/components/kurs/LessonView";
import { kursApi, kursErrorText } from "@/lib/kurs";
import { pensumApi } from "@/lib/pensum";
import { cn } from "@/lib/utils";
import type { AnswerSpec, AnswerStatus, KursPart, KursTask, SelfRating } from "@/types/kurs";
import type { RuleItem } from "@/types/pensum";

// --- shared with the exam page -------------------------------------------------------------

/** Values typed into a part: one list of boxes per answer line. */
export type Vals = string[][];

const boxes = (s: AnswerSpec) => (s.kind === "tekst" ? 0 : s.kind === "løsninger" ? Math.max(1, s.count ?? 1) : 1);
export const checkable = (p: KursPart) => p.answers.some((a) => a.kind !== "tekst");
export const isEmpty = (p: KursPart, v: Vals) => p.answers.some((a, j) => [...Array(boxes(a))].some((_, k) => !(v[j]?.[k] ?? "").trim()));
/** One string per answer line; a `løsninger` line's boxes are joined with "; ". */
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

// --- the Oppgaver tab ----------------------------------------------------------------------

type ItemState = {
    vals: Vals;
    tries: number;
    status: AnswerStatus | "empty" | null;
    feedback: string;
    hint: boolean;
    solution: string | null;
    showSolution: boolean;
    rating: SelfRating | null;
    error: string | null;
    busy: boolean;
};
const fresh = (): ItemState => ({ vals: [], tries: 0, status: null, feedback: "", hint: false, solution: null, showSolution: false, rating: null, error: null, busy: false });

const RATINGS: [SelfRating, string][] = [["ok", "Fikk det til"], ["partly", "Delvis"], ["no", "Ikke"]];
const LEVEL: Record<string, string> = { lett: "Lett", middels: "Middels", vanskelig: "Vanskelig" };

type Props = {
    tasks: KursTask[];
    rules: RuleItem[];
    videoFor: (ruleIds: string[]) => LessonVideo | undefined;
    onVideo: (ruleId: string) => void;
    onCorrect: (n: number) => void;
};

export function TaskPanel({ tasks, rules, videoFor, onVideo, onCorrect }: Props) {
    const items = tasks.flatMap((t, ti) =>
        t.parts.map((p) => ({ task: t, part: p, key: `${t.ref}#${p.label}`, label: t.parts.length > 1 ? `${ti + 1}${p.label.replace(/\)$/, "")}` : `${ti + 1}` })),
    );
    const [cur, setCur] = useState(0);
    const [st, setSt] = useState<Record<string, ItemState>>({});
    useEffect(() => onCorrect(Object.values(st).filter((x) => x.status === "correct").length), [st, onCorrect]);

    if (!items.length) return <Card><p className={muted}>Dette temaet har ingen oppgaver ennå.</p></Card>;

    const it = items[Math.min(cur, items.length - 1)];
    const s = st[it.key] ?? fresh();
    const update = (patch: Partial<ItemState>) =>
        setSt((o) => ({ ...o, [it.key]: { ...(o[it.key] ?? fresh()), ...patch } }));

    const canCheck = checkable(it.part);
    const unlocked = !canCheck || s.status === "correct" || s.status === "unchecked" || s.tries >= 2;
    const video = videoFor(it.task.rule_ids);
    const ruleNames = it.task.rule_ids.map((id) => rules.find((r) => r.id === id)?.label ?? id);

    async function check() {
        if (s.busy || s.status === "correct") return;
        if (isEmpty(it.part, s.vals)) return update({ status: "empty", error: null });
        update({ busy: true, error: null });
        try {
            const r = await kursApi.answer({ ref: it.task.ref, part: it.part.label, kind: "svar", answer: toAnswer(it.part, s.vals) });
            // «Kunne ikke sjekkes» unlocks the solution and does not use a try.
            update({ busy: false, status: r.status, feedback: r.feedback, tries: s.tries + (r.status === "wrong" ? 1 : 0), solution: r.solution_md ?? s.solution });
        } catch (e) {
            update({ busy: false, error: kursErrorText(e) });
        }
    }

    async function openSolution() {
        if (s.solution !== null) return update({ showSolution: true });
        update({ busy: true, error: null });
        try {
            update({ busy: false, showSolution: true, solution: await fetchSolution(it.task.ref, it.part.label) });
        } catch {
            update({ busy: false, error: "Kunne ikke hente løsningsforslaget. Prøv igjen." });
        }
    }

    async function rate(r: SelfRating) {
        update({ rating: r, error: null });
        try {
            await kursApi.selfRating(it.task.ref, it.part.label, r);
        } catch (e) {
            update({ rating: null, error: kursErrorText(e) });
        }
    }

    const tries2 = s.tries >= 2;
    const fb = {
        correct: <Feedback kind="ok" title="Riktig!" body={s.feedback || "Svaret stemmer. Se løsningsforslaget og sammenlign med utregningen din."} />,
        wrong: (
            <Feedback
                kind="bad"
                title="Ikke riktig ennå"
                body={tries2 ? "Du har prøvd to ganger. Se løsningsforslaget og finn ut hvor det gikk galt." : `${s.feedback ? `${s.feedback} ` : ""}Du har ett forsøk til før løsningsforslaget åpnes.`}
            />
        ),
        unchecked: (
            <Feedback
                kind="unk"
                title="Kunne ikke sjekkes"
                body={s.feedback || "Vi klarte ikke å lese svaret. Skriv tall som 0,5, −2 eller 1/2. Du kan også se løsningsforslaget og vurdere selv."}
            />
        ),
        empty: <Feedback kind="unk" title="Fyll inn svaret" body={isMulti(it.part) ? "Skriv inn alle svarene før du sjekker." : "Skriv inn svaret før du sjekker."} />,
    };

    return (
        <div className="flex flex-col gap-3 xl:gap-5">
            <div role="group" aria-label="Oppgaver" className="flex flex-wrap gap-1.5">
                {items.map((x, k) => {
                    const xs = st[x.key];
                    const ok = xs?.status === "correct";
                    return (
                        <button
                            key={x.key}
                            type="button"
                            onClick={() => setCur(k)}
                            aria-current={k === cur ? "true" : undefined}
                            aria-label={`Oppgave ${x.label}${ok ? ", riktig" : ""}`}
                            className={cn(
                                "min-h-11 min-w-11 rounded-lg border px-2.5 text-sm",
                                k === cur
                                    ? "border-stone-900 bg-stone-900 text-stone-50 dark:border-stone-50 dark:bg-stone-50 dark:text-stone-900"
                                    : ok || xs?.rating
                                      ? "border-yellow-600 bg-yellow-50 dark:bg-yellow-950/40"
                                      : "border-stone-300 bg-white dark:border-stone-700 dark:bg-stone-950",
                            )}
                        >
                            {x.label}
                            {ok && " ✓"}
                        </button>
                    );
                })}
            </div>

            <Card>
                <div className={cn("flex flex-wrap gap-x-2 gap-y-1 text-sm", muted)}>
                    <b className="text-stone-900 dark:text-stone-50">Oppgave {it.label}</b>
                    <span>·</span>
                    <span>{it.task.title}</span>
                    {it.task.level && (
                        <>
                            <span>·</span>
                            <span>{LEVEL[it.task.level]}</span>
                        </>
                    )}
                    {it.task.source && (
                        <>
                            <span>·</span>
                            <span>{sourceLine(it.task.source)}</span>
                        </>
                    )}
                    {ruleNames.length > 0 && (
                        <>
                            <span>·</span>
                            <span>regel: {ruleNames.join(", ")}</span>
                        </>
                    )}
                </div>
                <Markdown className="text-lg">{it.part.prompt_md}</Markdown>

                {canCheck ? (
                    <>
                        <div className="flex flex-wrap items-center gap-3">
                            <AnswerInputs id={`tk-${cur}`} part={it.part} vals={s.vals} onChange={(v) => update({ vals: v, status: s.status === "empty" ? null : s.status })} onEnter={check} disabled={s.status === "correct"} />
                            <Button variant="secondary" className={cn(TAP, YELLOW)} onClick={check} disabled={s.status === "correct" || s.busy}>
                                {s.busy ? "Sjekker …" : "Sjekk svar"}
                            </Button>
                        </div>
                        <p className={cn("text-sm", muted)}>Desimalkomma går fint: 0,5. Brøk: 1/2.</p>
                        {s.status && fb[s.status]}
                    </>
                ) : (
                    <p className={cn("text-sm", muted)}>Denne oppgaven sjekkes ikke automatisk. Regn den, og sammenlign med løsningsforslaget.</p>
                )}
                {s.error && <Feedback kind="unk" title="Noe gikk galt" body={s.error} />}

                <div className="flex flex-wrap gap-2">
                    {it.part.hint_md && (
                        <Button variant="outline" size="sm" className="h-11" aria-expanded={s.hint} onClick={() => update({ hint: !s.hint })}>
                            <CircleHelp aria-hidden /> {s.hint ? "Skjul hint" : "Vis hint"}
                        </Button>
                    )}
                    {video && (
                        <Button variant="outline" size="sm" className="h-11" onClick={() => onVideo(video.ruleId)}>
                            <Video aria-hidden /> Se video: {video.label}
                        </Button>
                    )}
                </div>
                {s.hint && (
                    <div className="rounded-md bg-yellow-50 px-3 py-2.5 dark:bg-yellow-950/40 xl:px-4 xl:py-3.5">
                        <b>Hint:</b> <Markdown>{it.part.hint_md}</Markdown>
                    </div>
                )}

                {unlocked ? (
                    s.showSolution ? (
                        <>
                            <div className="flex flex-col gap-2 rounded-lg bg-stone-50 px-3.5 py-3 dark:bg-stone-900 xl:px-5 xl:py-[18px]">
                                <b>Løsningsforslag</b>
                                <Markdown>{s.solution || "Løsningsforslaget mangler for denne oppgaven."}</Markdown>
                            </div>
                            <div className="flex flex-col gap-2">
                                <b>Hvordan gikk det?</b>
                                <div role="group" aria-label="Vurder deg selv" className="flex flex-wrap gap-2">
                                    {RATINGS.map(([v, l]) => (
                                        <button
                                            key={v}
                                            type="button"
                                            aria-pressed={s.rating === v}
                                            onClick={() => rate(v)}
                                            className={cn(
                                                "inline-flex min-h-11 items-center rounded-full border px-3 text-sm",
                                                s.rating === v ? "border-yellow-600 bg-yellow-200 dark:bg-yellow-900/60" : "border-stone-300 bg-white dark:border-stone-700 dark:bg-stone-950",
                                            )}
                                        >
                                            {l}
                                        </button>
                                    ))}
                                </div>
                                {s.rating && (
                                    <div className="flex flex-wrap items-center gap-2">
                                        <span className={cn("text-sm", muted)}>Lagret. Dette teller med i mestringen din.</span>
                                        {cur < items.length - 1 && (
                                            <Button variant="secondary" size="sm" className={cn("h-11 rounded-full", DARK)} onClick={() => setCur(cur + 1)}>
                                                Neste oppgave
                                            </Button>
                                        )}
                                    </div>
                                )}
                            </div>
                        </>
                    ) : (
                        <div>
                            <Button variant="secondary" className={cn(TAP, "rounded-full", DARK)} onClick={openSolution} disabled={s.busy}>
                                Vis løsningsforslag
                            </Button>
                        </div>
                    )
                ) : (
                    <p className={cn("flex items-center gap-1.5 text-sm", muted)}>
                        <Lock className="size-4" aria-hidden /> Løsningsforslaget åpnes når du har svart riktig eller prøvd to ganger.
                    </p>
                )}
            </Card>
        </div>
    );
}

const isMulti = (p: KursPart) => p.answers.reduce((n, a) => n + boxes(a), 0) > 1;

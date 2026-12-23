"use client";

import { useState } from "react";
import { Check, Video, X } from "lucide-react";

import { Button } from "@/components/ui/button";
import { Markdown } from "@/components/pensum/Markdown";
import { Card, DARK, Feedback, TAP, YELLOW, muted } from "@/components/kurs/ui";
import { kursApi, kursErrorText } from "@/lib/kurs";
import { cn } from "@/lib/utils";
import type { AnswerResult, McQuestion } from "@/types/kurs";
import type { LessonVideo } from "@/components/kurs/LessonView";

type Props = {
    questions: McQuestion[];
    videoFor: (ruleIds: string[]) => LessonVideo | undefined;
    onVideo: (ruleId: string) => void;
    onAnswered: (n: number) => void;
    onDone: () => void;
};

export function McPanel({ questions, videoFor, onVideo, onAnswered, onDone }: Props) {
    const [i, setI] = useState(0);
    const [pick, setPick] = useState<number | null>(null);
    const [result, setResult] = useState<AnswerResult | null>(null);
    const [res, setRes] = useState<(boolean | null)[]>(() => questions.map(() => null));
    const [busy, setBusy] = useState(false);
    const [error, setError] = useState<string | null>(null);

    if (!questions.length) return <Card><p className={muted}>Dette temaet har ingen flervalgsspørsmål ennå.</p></Card>;

    const answered = res.filter((r) => r !== null).length;

    if (i >= questions.length) {
        const ok = res.filter(Boolean).length;
        return (
            <Card>
                <h3 className="text-lg font-semibold">
                    Ferdig: {ok} av {questions.length} riktige
                </h3>
                <Progress res={res} />
                <p className={muted}>Gå til Oppgaver for å regne selv, eller ta et nytt sett.</p>
                <div className="flex flex-wrap gap-2">
                    <Button variant="secondary" className={cn(TAP, YELLOW)} onClick={onDone}>
                        Til oppgavene
                    </Button>
                    <Button
                        variant="outline"
                        className={TAP}
                        onClick={() => {
                            setRes(questions.map(() => null));
                            setI(0);
                            onAnswered(0);
                        }}
                    >
                        Nytt sett
                    </Button>
                </div>
            </Card>
        );
    }

    const q = questions[i];
    const checked = result !== null;
    const right = result?.status === "correct";
    const correctIdx = result?.correct_option;
    const video = checked && !right ? videoFor(q.rule_ids) : undefined;

    async function check() {
        if (pick === null || busy) return;
        setBusy(true);
        setError(null);
        try {
            const r = await kursApi.answer({ ref: q.ref, part: null, kind: "mc", answer: String(pick) });
            setResult(r);
            const next = res.map((v, k) => (k === i ? r.status === "correct" : v));
            setRes(next);
            onAnswered(next.filter((v) => v !== null).length);
        } catch (e) {
            setError(kursErrorText(e));
        } finally {
            setBusy(false);
        }
    }

    const nextQ = () => {
        setI(i + 1);
        setPick(null);
        setResult(null);
    };

    return (
        <div className="flex flex-col gap-3 xl:gap-5">
            <div className="flex justify-between">
                <b>
                    Spørsmål {i + 1} av {questions.length}
                </b>
                <span className={cn("text-sm", muted)}>{answered} besvart</span>
            </div>
            <Progress res={res} current={i} />
            <Markdown className="mt-2 text-lg">{q.stem_md}</Markdown>
            <div role="group" aria-label="Svaralternativer" className="flex flex-col gap-2 xl:gap-3">
                {q.options.map((o, k) => {
                    const isRight = checked && k === correctIdx;
                    const isWrong = checked && k === pick && !right;
                    return (
                        <button
                            key={k}
                            type="button"
                            aria-pressed={pick === k}
                            disabled={checked}
                            onClick={() => setPick(k)}
                            className={cn(
                                "flex min-h-[52px] w-full items-center gap-3 rounded-lg border bg-white px-3.5 py-2.5 text-left dark:bg-stone-950 xl:min-h-[60px] xl:px-[18px] xl:py-3.5",
                                "border-stone-300 dark:border-stone-700",
                                !checked && pick === k && "border-stone-900 ring-1 ring-inset ring-stone-900 dark:border-stone-100 dark:ring-stone-100",
                                isRight && "border-green-600 bg-green-50 dark:border-green-500 dark:bg-green-950",
                                isWrong && "border-red-600 bg-red-50 dark:border-red-500 dark:bg-red-950",
                                !checked && "cursor-pointer hover:bg-stone-50 dark:hover:bg-stone-900",
                            )}
                        >
                            <span className="flex size-7 shrink-0 items-center justify-center rounded-full border border-stone-300 text-sm font-semibold dark:border-stone-700">
                                {"ABCD"[k]}
                            </span>
                            <Markdown className="flex-1">{o.text_md}</Markdown>
                            {isRight && <Check className="size-[18px] shrink-0 text-green-700 dark:text-green-400" aria-label="Riktig svar" />}
                            {isWrong && <X className="size-[18px] shrink-0 text-red-700 dark:text-red-400" aria-label="Ditt svar" />}
                        </button>
                    );
                })}
            </div>
            {error && <Feedback kind="unk" title="Kunne ikke sjekke svaret" body={error} />}
            {checked &&
                (right ? (
                    <Feedback kind="ok" title="Riktig!" body={result.explanation_md || result.feedback} />
                ) : (
                    <Feedback kind={result.status === "unchecked" ? "unk" : "bad"} title={result.status === "unchecked" ? "Kunne ikke sjekkes" : "Ikke riktig"} body={result.explanation_md || result.feedback}>
                        {correctIdx !== undefined && q.options[correctIdx] && (
                            <span className={cn("flex flex-wrap items-baseline gap-1", muted)}>
                                Riktig svar: <Markdown className="inline-block">{q.options[correctIdx].text_md}</Markdown>
                            </span>
                        )}
                    </Feedback>
                ))}
            <div className="flex flex-wrap items-center justify-between gap-2">
                {video ? (
                    <Button variant="ghost" size="sm" className="h-11" onClick={() => onVideo(video.ruleId)}>
                        <Video aria-hidden /> Se video: {video.label}
                    </Button>
                ) : (
                    <span />
                )}
                {checked ? (
                    <Button variant="secondary" className={cn(TAP, "rounded-full", DARK)} onClick={nextQ}>
                        {i === questions.length - 1 ? "Se resultat" : "Neste"}
                    </Button>
                ) : (
                    <Button variant="secondary" className={cn(TAP, "rounded-full", DARK)} onClick={check} disabled={pick === null || busy}>
                        {busy ? "Sjekker …" : "Sjekk"}
                    </Button>
                )}
            </div>
        </div>
    );
}

function Progress({ res, current }: { res: (boolean | null)[]; current?: number }) {
    return (
        <div className="flex gap-1" aria-hidden>
            {res.map((r, k) => (
                <i
                    key={k}
                    className={cn(
                        "h-1.5 flex-1 rounded-full",
                        k === current ? "bg-stone-900 dark:bg-stone-100" : r === true ? "bg-green-600" : r === false ? "bg-red-600" : "bg-stone-200 dark:bg-stone-800",
                    )}
                />
            ))}
        </div>
    );
}

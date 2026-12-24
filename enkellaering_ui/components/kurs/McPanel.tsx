"use client";

import { useEffect, useRef, useState } from "react";
import { Check, X } from "lucide-react";

import { Markdown } from "@/components/pensum/Markdown";
import { Feedback } from "@/components/kurs/ui";
import { kursApi, kursErrorText } from "@/lib/kurs";
import { cn } from "@/lib/utils";
import type { ItemState } from "@/lib/kursFlow";
import type { McQuestion, ResultRow } from "@/types/kurs";

/** What the answer (or the lesson, after a reload) told us about a question. */
export type McInfo = { correct_option?: number; explanation_md?: string };

type Props = {
    q: McQuestion;
    /** Rows in this attempt; one answer finishes the question. */
    state: ItemState;
    info: McInfo;
    onResult: (row: ResultRow, info: McInfo) => void;
};

/** One Flervalg question: tapping an option answers it; then «Riktig.» or «Ikke helt.» with «Riktig svar: …». */
export function McItem({ q, state, info, onResult }: Props) {
    const [busy, setBusy] = useState<number | null>(null);
    const [error, setError] = useState<string | null>(null);
    const row = state.finished ? state.rows[0] : undefined;
    const picked = row?.picked ?? busy;
    const right = row?.status === "correct";
    const correctIdx = row ? info.correct_option : undefined;
    // The picked option becomes disabled; move focus to the feedback so the keyboard user isn't dropped on <body>.
    const fb = useRef<HTMLDivElement>(null);
    const answered = useRef(false);
    useEffect(() => {
        if (row && answered.current) fb.current?.focus({ preventScroll: true });
        answered.current = false;
    }, [row]);

    async function answer(k: number) {
        if (row || busy !== null) return;
        setBusy(k);
        setError(null);
        answered.current = true;
        try {
            const r = await kursApi.answer({ ref: q.ref, part: null, kind: "mc", answer: String(k) });
            onResult({ status: r.status, at: "", picked: k }, { correct_option: r.correct_option, explanation_md: r.explanation_md });
        } catch (e) {
            setError(kursErrorText(e));
        } finally {
            setBusy(null);
        }
    }

    return (
        <div className="flex flex-col gap-3 xl:gap-4">
            <Markdown className="text-lg">{q.stem_md}</Markdown>
            <div role="group" aria-label="Svaralternativer" className="flex flex-col gap-2 xl:gap-3">
                {q.options.map((o, k) => {
                    const isRight = !!row && k === correctIdx;
                    const isWrong = !!row && k === picked && !right;
                    return (
                        <button
                            key={k}
                            type="button"
                            aria-pressed={picked === k}
                            disabled={!!row || busy !== null}
                            onClick={() => answer(k)}
                            className={cn(
                                "flex min-h-[52px] w-full items-center gap-3 rounded-lg border bg-white px-3.5 py-2.5 text-left dark:bg-stone-950 xl:min-h-[60px] xl:px-[18px] xl:py-3.5",
                                "border-stone-300 disabled:cursor-default dark:border-stone-700",
                                busy === k && "border-stone-900 ring-1 ring-inset ring-stone-900 dark:border-stone-100 dark:ring-stone-100",
                                isRight && "border-green-600 bg-green-50 dark:border-green-500 dark:bg-green-950",
                                isWrong && "border-red-600 bg-red-50 dark:border-red-500 dark:bg-red-950",
                                !row && busy === null && "cursor-pointer hover:bg-stone-50 dark:hover:bg-stone-900",
                            )}
                        >
                            <span className="flex size-7 shrink-0 items-center justify-center rounded-full border border-stone-300 text-sm font-semibold dark:border-stone-700">
                                {"ABCDEFGH"[k]}
                            </span>
                            <Markdown className="flex-1">{o.text_md}</Markdown>
                            {isRight && <Check className="size-[18px] shrink-0 text-green-700 dark:text-green-400" aria-label="Riktig svar" />}
                            {isWrong && <X className="size-[18px] shrink-0 text-red-700 dark:text-red-400" aria-label="Ditt svar" />}
                        </button>
                    );
                })}
            </div>
            {error && <Feedback kind="unk" title="Kunne ikke sjekke svaret" body={error} />}
            <div ref={fb} tabIndex={-1} className="outline-none">
                {row &&
                    (right ? (
                        <Feedback kind="ok" title="Riktig." body={info.explanation_md?.replace(/^Riktig[.!]\s*/, "")} />
                    ) : (
                        <Feedback kind="bad" title="Ikke helt.">
                            {correctIdx !== undefined && q.options[correctIdx] && (
                                <span className="flex flex-wrap items-baseline gap-1 text-stone-800 dark:text-stone-200">
                                    Riktig svar: <Markdown className="inline-block">{q.options[correctIdx].text_md}</Markdown>
                                </span>
                            )}
                            {info.explanation_md && <Markdown className="text-stone-800 dark:text-stone-200">{info.explanation_md}</Markdown>}
                        </Feedback>
                    ))}
            </div>
        </div>
    );
}

"use client";

import { useEffect, useState } from "react";
import { X } from "lucide-react";

import { Button } from "@/components/ui/button";
import { Checkbox } from "@/components/ui/checkbox";
import { Select, SelectContent, SelectGroup, SelectItem, SelectLabel, SelectTrigger, SelectValue } from "@/components/ui/select";
import { Skeleton } from "@/components/ui/skeleton";
import { Markdown } from "@/components/pensum/Markdown";
import { useFetch } from "@/hooks/use-fetch";
import { LAST_CHAPTER_KEY } from "@/lib/pensum";
import type { Catalog, ChapterResponse, LessonRule } from "@/types/pensum";

/** Same cap as the server (MAX_LESSON_RULES in pensum/curriculum/queries.py). */
const MAX_PICKS = 50;

const key = (r: Pick<LessonRule, "subject_id" | "chapter_id" | "topic_id" | "rule_id">) =>
    `${r.subject_id}/${r.chapter_id}/${r.topic_id}/${r.rule_id}`;

/** «Hva jobbet dere med?» in Registrer time: fag → kapittel → the topics' named rules as checkboxes. Picks are kept across chapters. */
export function LessonPensumPicker({ value, onChange }: { value: LessonRule[]; onChange: (next: LessonRule[]) => void }) {
    const [catalog, catalogLoading, catalogError] = useFetch<Catalog | null>("/pensum/catalog", (j) => j as Catalog, null, { auth: false });
    const [subjectId, setSubjectId] = useState<string>("");
    const [chapterId, setChapterId] = useState<string>("");

    const subjects = catalog?.stages.flatMap((g) => g.subjects) ?? [];
    const subject = subjects.find((s) => s.id === subjectId);

    // Start on the chapter the teacher used last (here or in Pensumhjelp).
    useEffect(() => {
        if (!catalog || subjectId) return;
        try {
            const last = JSON.parse(localStorage.getItem(LAST_CHAPTER_KEY) ?? "null") as { subjectId: string; chapterId: string } | null;
            const s = last && catalog.stages.flatMap((g) => g.subjects).find((x) => x.id === last.subjectId);
            if (s && s.chapters.some((c) => c.id === last.chapterId)) {
                setSubjectId(s.id);
                setChapterId(last.chapterId);
            }
        } catch {
            // no saved chapter: the teacher picks one
        }
    }, [catalog, subjectId]);

    const path = subjectId && chapterId ? `/pensum/kb/${subjectId}/${chapterId}` : null;
    const [chapter, chapterLoading, chapterError] = useFetch<ChapterResponse | null>(path, (j) => j as ChapterResponse, null, { auth: false });

    const pickChapter = (id: string) => {
        setChapterId(id);
        try {
            localStorage.setItem(LAST_CHAPTER_KEY, JSON.stringify({ subjectId, chapterId: id }));
        } catch {
            // private mode: just don't remember
        }
    };

    const picked = new Set(value.map(key));
    const full = value.length >= MAX_PICKS;
    const toggle = (rule: LessonRule, on: boolean) => onChange(on ? [...value, rule] : value.filter((r) => key(r) !== key(rule)));

    return (
        <div className="flex flex-col gap-3">
            <div className="flex flex-col gap-0.5">
                <span className="font-medium">Hva jobbet dere med? (valgfritt)</span>
                <span className="text-sm text-stone-600 dark:text-stone-400">
                    Velg kapittel og kryss av. Foreldrene ser det i e-posten og på Min side.
                </span>
            </div>

            {catalogLoading && <Skeleton className="h-10 w-full" />}
            {catalogError && <p className="text-sm text-red-700">Kunne ikke hente fagene: {catalogError}</p>}
            {catalog && (
                <div className="grid grid-cols-1 gap-2 sm:grid-cols-2">
                    <Select
                        value={subjectId}
                        onValueChange={(id) => {
                            setSubjectId(id);
                            setChapterId("");
                        }}
                    >
                        <SelectTrigger aria-label="Fag">
                            <SelectValue placeholder="Velg fag" />
                        </SelectTrigger>
                        <SelectContent>
                            {catalog.stages.map((g) => (
                                <SelectGroup key={g.stage}>
                                    <SelectLabel>{g.stage}</SelectLabel>
                                    {g.subjects.map((s) => (
                                        <SelectItem key={s.id} value={s.id} className="py-2.5">
                                            {s.name}
                                        </SelectItem>
                                    ))}
                                </SelectGroup>
                            ))}
                        </SelectContent>
                    </Select>
                    <Select value={chapterId} onValueChange={pickChapter} disabled={!subject}>
                        <SelectTrigger aria-label="Kapittel">
                            <SelectValue placeholder="Velg kapittel" />
                        </SelectTrigger>
                        <SelectContent>
                            {subject?.chapters.map((c) => (
                                <SelectItem key={c.id} value={c.id} className="py-2.5">
                                    {c.title}
                                </SelectItem>
                            ))}
                        </SelectContent>
                    </Select>
                </div>
            )}

            {chapterLoading && <Skeleton className="h-32 w-full" />}
            {chapterError && <p className="text-sm text-red-700">Kunne ikke hente kapittelet: {chapterError}</p>}
            {chapter && !chapterLoading && (
                <div className="flex flex-col gap-4 rounded-lg border border-stone-200 p-3 dark:border-stone-800">
                    {chapter.chapter.topics.map((t) => (
                        <fieldset key={t.id} className="flex min-w-0 flex-col gap-2">
                            <legend className="mb-1 text-sm font-semibold">{t.title}</legend>
                            <div className="grid grid-cols-1 gap-1 sm:grid-cols-2">
                                {t.rules.map((r) => {
                                    const rule: LessonRule = {
                                        subject_id: chapter.subject.id,
                                        chapter_id: chapter.chapter.id,
                                        topic_id: t.id,
                                        rule_id: r.id,
                                        subject: chapter.subject.name,
                                        chapter: chapter.chapter.title,
                                        topic: t.title,
                                        rule: r.label,
                                    };
                                    const id = `lesson-rule-${key(rule).replaceAll("/", "-")}`;
                                    return (
                                        <label key={r.id} htmlFor={id} className="flex min-h-10 min-w-0 cursor-pointer items-center gap-2.5 rounded-md px-2 hover:bg-stone-50 dark:hover:bg-stone-900">
                                            <Checkbox
                                                id={id}
                                                checked={picked.has(key(rule))}
                                                disabled={full && !picked.has(key(rule))}
                                                onCheckedChange={(on) => toggle(rule, on === true)}
                                            />
                                            <Markdown className="min-w-0 text-sm">{r.label}</Markdown>
                                        </label>
                                    );
                                })}
                            </div>
                        </fieldset>
                    ))}
                </div>
            )}

            {value.length > 0 && (
                <div className="flex flex-col gap-1.5">
                    <span className="text-sm font-medium">
                        Valgt ({value.length}
                        {full ? ` av maks ${MAX_PICKS}` : ""})
                    </span>
                    <ul className="flex flex-wrap gap-1.5">
                        {value.map((r) => (
                            <li key={key(r)} className="flex min-w-0 items-center gap-1 rounded-2xl border border-yellow-500 bg-yellow-50 py-0.5 pl-3 pr-1 text-sm text-yellow-950 dark:bg-yellow-950 dark:text-yellow-50">
                                {/* Long chapter › topic names must wrap inside the chip, or the chip widens the page on phones. */}
                                <div id={`chip-${key(r).replaceAll("/", "-")}`} className="flex min-w-0 flex-wrap items-baseline gap-x-1">
                                    <span>{r.chapter} › {r.topic}:</span>
                                    <Markdown className="min-w-0 text-sm font-medium">{r.rule}</Markdown>
                                </div>
                                {/* The label is plain "Fjern": r.rule is raw LaTeX; the description reads the rendered chip (KaTeX MathML).
                                    The ::after pads the 28 px button to a 40 px touch target. */}
                                <Button
                                    type="button"
                                    variant="ghost"
                                    size="icon"
                                    className="relative size-7 shrink-0 rounded-full after:absolute after:-inset-1.5 after:content-['']"
                                    aria-label="Fjern"
                                    aria-describedby={`chip-${key(r).replaceAll("/", "-")}`}
                                    onClick={() => toggle(r, false)}
                                >
                                    <X />
                                </Button>
                            </li>
                        ))}
                    </ul>
                </div>
            )}
        </div>
    );
}

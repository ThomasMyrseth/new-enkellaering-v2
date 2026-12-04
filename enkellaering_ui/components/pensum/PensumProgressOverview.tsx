import Link from "next/link";

import { Markdown } from "@/components/pensum/Markdown";
import type { LessonRule } from "@/types/pensum";

type Lesson = { started_at: string; was_canselled?: boolean | null; pensum?: LessonRule[] | null };

type RuleRow = { label: string; dates: Date[] };
type TopicRow = { title: string; rules: Map<string, RuleRow> };
type ChapterRow = { subject: string; subjectId: string; chapterId: string; title: string; topics: Map<string, TopicRow> };

const DATE = new Intl.DateTimeFormat("nb-NO", { day: "numeric", month: "short", year: "numeric" });

/** Group every ticked rule ever by chapter › topic › rule, newest first. Lessons without a checklist (older ones) are skipped. */
export function groupLessonRules(lessons: Lesson[]): ChapterRow[] {
    const chapters = new Map<string, ChapterRow>();
    const sorted = [...lessons]
        .filter((l) => !l.was_canselled && Array.isArray(l.pensum) && l.pensum.length > 0)
        .sort((a, b) => new Date(b.started_at).getTime() - new Date(a.started_at).getTime());
    for (const lesson of sorted) {
        const date = new Date(lesson.started_at);
        for (const r of lesson.pensum ?? []) {
            const chapterKey = `${r.subject_id}/${r.chapter_id}`;
            let chapter = chapters.get(chapterKey);
            if (!chapter) {
                chapter = { subject: r.subject, subjectId: r.subject_id, chapterId: r.chapter_id, title: r.chapter, topics: new Map() };
                chapters.set(chapterKey, chapter);
            }
            let topic = chapter.topics.get(r.topic_id);
            if (!topic) {
                topic = { title: r.topic, rules: new Map() };
                chapter.topics.set(r.topic_id, topic);
            }
            let rule = topic.rules.get(r.rule_id);
            if (!rule) {
                rule = { label: r.rule, dates: [] };
                topic.rules.set(r.rule_id, rule);
            }
            // a group lesson stores the same list on each row; one date per lesson day is enough
            if (!rule.dates.some((d) => d.toDateString() === date.toDateString())) rule.dates.push(date);
        }
    }
    return [...chapters.values()];
}

/** «Dette har vi jobbet med så langt»: always open, every chapter the teacher has ticked for this student. */
export function PensumProgressOverview({
    lessons,
    title = "Dette har vi jobbet med så langt",
    description = "Læreren krysser av hva dere har gått gjennom når timen registreres.",
}: {
    lessons: Lesson[];
    title?: string;
    description?: string;
}) {
    const chapters = groupLessonRules(lessons);
    return (
        <section className="flex w-full flex-col gap-4 rounded-lg bg-white p-4 dark:bg-stone-950 sm:p-6">
            <div className="flex flex-col gap-1">
                <h2 className="text-xl font-semibold tracking-tight">{title}</h2>
                <p className="text-sm text-stone-600 dark:text-stone-400">{description}</p>
            </div>
            {chapters.length === 0 ? (
                <p className="rounded-lg bg-stone-50 p-4 text-sm text-stone-700 dark:bg-stone-900 dark:text-stone-300">
                    Læreren har ikke krysset av pensum for noen timer ennå.
                </p>
            ) : (
                <ul className="flex flex-col gap-3">
                    {chapters.map((c) => (
                        <li key={`${c.subjectId}/${c.chapterId}`} className="flex min-w-0 flex-col gap-3 rounded-lg border border-stone-200 p-4 dark:border-stone-800">
                            <div className="flex flex-wrap items-baseline gap-x-2 gap-y-1">
                                <Link
                                    href={`/pensum/${c.subjectId}/${c.chapterId}`}
                                    className="text-lg font-semibold underline-offset-2 hover:underline max-lg:inline-flex max-lg:min-h-10 max-lg:items-center"
                                >
                                    {c.title}
                                </Link>
                                <span className="text-sm text-stone-600 dark:text-stone-400">{c.subject}</span>
                            </div>
                            {[...c.topics.entries()].map(([topicId, t]) => (
                                <div key={topicId} className="flex min-w-0 flex-col gap-1.5">
                                    <h3 className="text-sm font-semibold text-stone-700 dark:text-stone-300">{t.title}</h3>
                                    <ul className="flex flex-col gap-1.5">
                                        {[...t.rules.entries()].map(([ruleId, r]) => (
                                            <li key={ruleId} className="flex min-w-0 flex-wrap items-baseline gap-x-2 gap-y-0.5">
                                                <span aria-hidden className="size-1.5 shrink-0 self-center rounded-full bg-yellow-500" />
                                                <Markdown className="min-w-0 font-medium">{r.label}</Markdown>
                                                <span className="text-sm text-stone-600 dark:text-stone-400">· {r.dates.map((d) => DATE.format(d)).join(", ")}</span>
                                            </li>
                                        ))}
                                    </ul>
                                </div>
                            ))}
                        </li>
                    ))}
                </ul>
            )}
        </section>
    );
}

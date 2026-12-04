"use client";

import Link from "next/link";
import { ArrowRight, Link2 } from "lucide-react";

import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@/components/ui/accordion";
import { Button } from "@/components/ui/button";
import { Markdown } from "@/components/pensum/Markdown";
import { TaskCard, copyLink } from "@/components/pensum/TaskBits";
import { BASE_URL } from "@/lib/CONSTS";
import { kbHref } from "@/lib/pensum";
import type { ChapterResponse, Figure, TaskSummary, Topic } from "@/types/pensum";

function KeyPoints({ md }: { md: string }) {
    const items = md
        .split("\n")
        .filter((l) => l.trim().startsWith("- "))
        .map((l) => l.trim().slice(2));
    if (!items.length) return <Markdown>{md}</Markdown>;
    return (
        <ul className="flex flex-col divide-y divide-stone-100 rounded-lg border border-stone-200 dark:divide-stone-800 dark:border-stone-800">
            {items.map((item, i) => (
                <li key={i} className="flex min-w-0 items-start gap-3 p-3">
                    <span aria-hidden className="mt-2 size-1.5 shrink-0 rounded-full bg-yellow-500" />
                    <Markdown className="min-w-0">{item}</Markdown>
                </li>
            ))}
        </ul>
    );
}

export function TopicSection({ topic, onSendToChat, headingAs: H = "h4" }: { topic: Topic; onSendToChat?: (t: TaskSummary) => void; headingAs?: "h2" | "h4" }) {
    const exam = topic.tasks.filter((t) => t.kind === "eksamen");
    const practice = topic.tasks.filter((t) => t.kind === "oving");
    return (
        <div className="flex flex-col gap-6">
            {topic.intro_md && <Markdown className="text-stone-700 dark:text-stone-300">{topic.intro_md}</Markdown>}
            <section className="flex flex-col gap-3">
                <H className="text-base font-semibold">Regler eleven må kunne</H>
                <div className="rounded-lg bg-stone-50 p-4 dark:bg-stone-900">
                    <Markdown>{topic.rules_md}</Markdown>
                </div>
            </section>
            <section className="flex flex-col gap-3">
                <H className="text-base font-semibold">Nøkkelpunkter å gå gjennom</H>
                <KeyPoints md={topic.key_points_md} />
            </section>
            {exam.length > 0 && (
                <section className="flex flex-col gap-3">
                    <div className="flex flex-wrap items-baseline gap-2">
                        <H className="text-base font-semibold">Eksamensoppgaver</H>
                        <span className="text-sm text-stone-600 dark:text-stone-400">Nye oppgaver bygget på ekte eksamener. Kilden står på hver oppgave.</span>
                    </div>
                    {exam.map((t) => (
                        <TaskCard key={t.id} task={t} onSendToChat={onSendToChat} />
                    ))}
                </section>
            )}
            {practice.length > 0 && (
                <section className="flex flex-col gap-3">
                    <H className="text-base font-semibold">Øvingsoppgaver</H>
                    {practice.map((t) => (
                        <TaskCard key={t.id} task={t} onSendToChat={onSendToChat} />
                    ))}
                </section>
            )}
        </div>
    );
}

/** `standalone`: the figure's own page, so the title is the page heading and there is nothing to open. */
export function FigureCard({ figure, standalone = false }: { figure: Figure; standalone?: boolean }) {
    const href = kbHref(figure.ref);
    return (
        <div className="flex flex-col gap-3 rounded-lg border border-stone-200 bg-white p-4 dark:border-stone-800 dark:bg-stone-950">
            <div className="flex flex-wrap items-center justify-between gap-2">
                {standalone ? (
                    <h1 className="text-2xl font-semibold tracking-tight">{figure.title}</h1>
                ) : (
                    <span className="font-semibold">{figure.title}</span>
                )}
                <div className="flex gap-2">
                    {!standalone && (
                        <Button asChild variant="outline" size="sm" className="max-lg:h-10">
                            <Link href={href}>Åpne figur</Link>
                        </Button>
                    )}
                    <Button variant="outline" size="sm" className="max-lg:h-10" onClick={() => copyLink(href)}>
                        <Link2 /> Del lenke
                    </Button>
                </div>
            </div>
            <iframe
                title={figure.title}
                src={`${BASE_URL}${figure.html_path}`}
                sandbox="allow-scripts"
                loading="lazy"
                className="h-[480px] w-full rounded-md border sm:h-[580px] border-stone-100 bg-white dark:border-stone-800"
            />
        </div>
    );
}

export function ChapterOverview({ data, onSendToChat, titleAs: Title = "h2" }: { data: ChapterResponse; onSendToChat?: (t: TaskSummary) => void; titleAs?: "h1" | "h2" }) {
    const { subject, chapter } = data;
    const chapterPath = `/pensum/${subject.id}/${chapter.id}`;
    return (
        <div className="flex flex-col gap-6 min-w-0">
            <div className="flex flex-wrap items-end justify-between gap-3">
                <div className="flex flex-col gap-1">
                    <span className="text-sm text-stone-600 dark:text-stone-400">
                        {/* "Matematikk 7. trinn" already names its stage */}
                        {subject.name}
                        {subject.name.includes(subject.stage) ? "" : ` · ${subject.stage}`} · LK20
                    </span>
                    <Title className="text-3xl font-semibold tracking-tight">{chapter.title}</Title>
                </div>
                <Button variant="outline" size="sm" className="max-lg:h-10" onClick={() => copyLink(chapterPath)}>
                    <Link2 /> Del kapittel
                </Button>
            </div>

            {chapter.intro_md && <Markdown className="text-stone-700 dark:text-stone-300">{chapter.intro_md}</Markdown>}

            <div className="flex flex-col gap-2 rounded-lg border border-stone-200 bg-stone-50 p-4 dark:border-stone-800 dark:bg-stone-900">
                <div className="flex flex-wrap items-baseline justify-between gap-2">
                    <span className="text-xs font-semibold uppercase tracking-wide text-stone-600 dark:text-stone-400">
                        Kompetansemål som dekkes · {subject.curriculum_code}
                    </span>
                </div>
                <ul className="flex flex-col gap-2">
                    {chapter.aims.map((aim) => (
                        <li key={aim} className="border-l-2 border-stone-300 pl-3 text-sm dark:border-stone-700">
                            «{aim}»
                        </li>
                    ))}
                </ul>
            </div>

            {/* Keeps the heading order valid: the accordion triggers are h3. */}
            <h2 className="sr-only">Temaer</h2>
            {/* Closed by default, so a chapter opens as a short list of topics instead of everything at once. */}
            <Accordion type="multiple" className="flex flex-col gap-2">
                {chapter.topics.map((topic) => (
                    <AccordionItem
                        key={topic.id}
                        value={topic.id}
                        className="rounded-lg border border-stone-200 px-4 dark:border-stone-800 [&>[role=region][data-state=closed]]:hidden"
                    >
                        <AccordionTrigger className="text-left text-lg font-semibold hover:no-underline">{topic.title}</AccordionTrigger>
                        {/* forceMount: closed topics stay in the server HTML, so the public page keeps its content and task links for
                            search engines. Radix does not set `hidden` on force-mounted content, so the item's class hides it while closed. */}
                        <AccordionContent forceMount className="flex flex-col gap-4 pb-6">
                            <Link
                                href={`${chapterPath}/${topic.id}`}
                                className="inline-flex w-fit items-center gap-1 text-sm font-medium text-amber-800 underline-offset-2 hover:underline dark:text-amber-300 max-lg:min-h-10"
                            >
                                Åpne temasiden <ArrowRight className="size-4" />
                            </Link>
                            <TopicSection topic={topic} onSendToChat={onSendToChat} />
                        </AccordionContent>
                    </AccordionItem>
                ))}
            </Accordion>

            {chapter.figures.length > 0 && (
                <section className="flex flex-col gap-3">
                    <h4 className="text-base font-semibold">Figurer</h4>
                    {chapter.figures.map((f) => (
                        <FigureCard key={f.id} figure={f} />
                    ))}
                </section>
            )}
        </div>
    );
}

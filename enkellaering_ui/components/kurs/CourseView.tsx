"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { ChevronRight, Repeat } from "lucide-react";

import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@/components/ui/accordion";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Bar, Card, Crumbs, Dots, Gate, TAP, YELLOW, muted, useKursSession } from "@/components/kurs/ui";
import { kursApi, kursErrorText, lessonHref, repeatReason, shortName, subjectLabel } from "@/lib/kurs";
import { Markdown } from "@/components/pensum/Markdown";
import { cn } from "@/lib/utils";
import type { KursCourse, RepeatItem } from "@/types/kurs";

export type CourseOutline = {
    id: string;
    name: string;
    chapters: { id: string; title: string; intro_md: string; aims: string[]; topics: { id: string; title: string; videos: number }[] }[];
};

export function RepeatList({ items, withSubject = false }: { items: RepeatItem[]; withSubject?: boolean }) {
    return (
        <Card>
            <h3 className="flex items-center gap-2 text-lg font-semibold">
                <Repeat className="size-[18px]" aria-hidden /> Repeter
            </h3>
            {items.length === 0 && <p className={cn("text-sm", muted)}>Ingenting å repetere ennå. Øv på et tema, så foreslår vi repetisjon her.</p>}
            {items.map((r) => (
                <Link key={r.ref} href={lessonHref(r.ref)} className="flex min-h-11 items-center justify-between gap-3 text-stone-900 dark:text-stone-50">
                    <span className="flex flex-col">
                        <b>{r.title}</b>
                        <span className={cn("text-sm", muted)}>
                            {withSubject && `${subjectLabel(r.ref.split("/")[0])} · `}
                            {repeatReason(r)}
                        </span>
                    </span>
                    <Dots pct={r.mastery} />
                </Link>
            ))}
        </Card>
    );
}

export function CourseView({ course }: { course: CourseOutline }) {
    const session = useKursSession();
    const [data, setData] = useState<KursCourse | null>(null);
    const [error, setError] = useState<string | null>(null);
    const learner = session.learner;
    const topicCount = course.chapters.reduce((n, c) => n + c.topics.length, 0);

    const load = () => {
        setError(null);
        kursApi.course(course.id).then(setData, (e) => setError(kursErrorText(e)));
    };
    useEffect(() => {
        if (learner) load();
        // eslint-disable-next-line react-hooks/exhaustive-deps
    }, [learner, course.id]);

    const mastery = (chapterId: string, topicId: string) => data?.topics[`${course.id}/${chapterId}/${topicId}`]?.mastery ?? null;
    const contChapter = data?.continue?.ref.split("/")[1];
    const [open, setOpen] = useState<string[]>([course.chapters[0]?.id].filter(Boolean));
    useEffect(() => {
        if (contChapter) setOpen((o) => (o.includes(contChapter) ? o : [...o, contChapter]));
    }, [contChapter]);

    return (
        <>
            <Crumbs items={[{ label: "Kurs", href: "/kurs" }, { label: shortName(course.name) }]} />
            <div className="flex flex-wrap items-end justify-between gap-4">
                <div className="flex flex-col gap-1">
                    <h1 className="text-[clamp(26px,5vw,40px)] font-semibold tracking-tight">{course.name}</h1>
                    <p className={muted}>
                        {course.chapters.length} kapitler · {topicCount} temaer · video, flervalg og oppgaver
                    </p>
                </div>
                {learner && data && (
                    <div className="flex min-w-[200px] flex-col gap-1.5">
                        <div className="flex justify-between text-sm">
                            <span>Fremgang i faget</span>
                            <b>{data.progress} %</b>
                        </div>
                        <Bar pct={data.progress} label={`Fremgang ${data.progress} prosent`} />
                    </div>
                )}
            </div>

            <div className="grid items-start gap-6 xl:grid-cols-[minmax(0,1fr)_380px] xl:gap-10">
                <div className="flex min-w-0 flex-col gap-2">
                    {error && <p className={cn("mb-2 text-sm", muted)}>{error}</p>}
                    {data?.continue && (
                        <Link
                            href={lessonHref(data.continue.ref)}
                            className="mb-2 flex flex-wrap items-center justify-between gap-3 rounded-lg border border-yellow-300 bg-yellow-50 p-4 text-stone-900 dark:border-yellow-900 dark:bg-yellow-950/40 dark:text-stone-50 xl:rounded-xl xl:p-6"
                        >
                            <span className="flex flex-col">
                                <span className={cn("text-sm", muted)}>Fortsett der du slapp</span>
                                <span>
                                    <b>{data.continue.title}</b>
                                    {data.continue.item_label && ` · ${data.continue.item_label}`}
                                </span>
                            </span>
                            <span className={cn("inline-flex h-9 items-center rounded-md px-3 text-sm font-medium", YELLOW)}>Fortsett</span>
                        </Link>
                    )}
                    {/* AccordionTrigger renders h3s: keep the outline h1 > h2 > h3 */}
                    <h2 className="sr-only">Kapitler</h2>
                    <Accordion type="multiple" value={open} onValueChange={setOpen} className="flex flex-col gap-2">
                        {course.chapters.map((ch, ci) => {
                            const started = ch.topics.filter((t) => mastery(ch.id, t.id) !== null).length;
                            return (
                                <AccordionItem
                                    key={ch.id}
                                    value={ch.id}
                                    className="rounded-lg border border-stone-200 bg-white dark:border-stone-800 dark:bg-stone-950 xl:rounded-xl [&>[role=region][data-state=closed]]:hidden"
                                >
                                    <AccordionTrigger className="min-h-14 gap-3 px-4 py-3.5 text-left hover:no-underline xl:min-h-16 xl:px-6 xl:py-[18px]">
                                        <span className="flex flex-1 flex-col">
                                            <span className={cn("text-sm font-normal", muted)}>Kapittel {ci + 1}</span>
                                            <b className="text-[17px]">{ch.title}</b>
                                        </span>
                                        <span className={cn("text-sm font-normal", muted)}>
                                            {learner && data ? `${started}/${ch.topics.length} startet` : `${ch.topics.length} temaer`}
                                        </span>
                                    </AccordionTrigger>
                                    {/* forceMount: closed chapters stay in the server HTML (topic links for search engines); the item class hides them. */}
                                    <AccordionContent forceMount className="pb-0 text-base">
                                        {ch.topics.map((t) => {
                                            const m = mastery(ch.id, t.id);
                                            return (
                                                <Link
                                                    key={t.id}
                                                    href={`/kurs/${course.id}/${ch.id}/${t.id}`}
                                                    className="grid grid-cols-[minmax(0,1fr)_auto] items-center gap-x-3 gap-y-2 border-t border-stone-200 px-4 py-3 text-stone-900 hover:bg-stone-50 dark:border-stone-800 dark:text-stone-50 dark:hover:bg-stone-900 md:grid-cols-[minmax(0,1fr)_180px_auto] xl:grid-cols-[minmax(0,1fr)_260px_auto] xl:gap-5 xl:px-6 xl:py-4"
                                                >
                                                    <span className="font-semibold">
                                                        {t.title}{" "}
                                                        {t.videos > 0 && (
                                                            <Badge variant="secondary" className="ml-1 font-normal">
                                                                {t.videos === 1 ? "1 video" : `${t.videos} videoer`}
                                                            </Badge>
                                                        )}
                                                    </span>
                                                    {learner && data ? (
                                                        <>
                                                            <span className="col-span-full row-start-2 md:col-span-1 md:row-start-auto">
                                                                {m !== null ? <Bar pct={m} label={`Mestring ${m} prosent`} /> : <span className={cn("text-sm", muted)}>Ikke startet</span>}
                                                            </span>
                                                            <span className="min-w-[42px] text-right text-sm">{m !== null ? `${m} %` : ""}</span>
                                                        </>
                                                    ) : (
                                                        <>
                                                            <span className={cn("col-span-full row-start-2 text-sm md:col-span-1 md:row-start-auto", muted)}>
                                                                Video · Regler · Flervalg · Oppgaver
                                                            </span>
                                                            <ChevronRight className="size-[18px]" aria-hidden />
                                                        </>
                                                    )}
                                                </Link>
                                            );
                                        })}
                                        {(ch.intro_md || ch.aims.length > 0) && (
                                            <div className="flex flex-col gap-3 border-t border-stone-200 px-4 py-3 dark:border-stone-800 xl:px-6 xl:py-4">
                                                {ch.intro_md && <Markdown className="text-stone-700 dark:text-stone-300">{ch.intro_md}</Markdown>}
                                                {ch.aims.length > 0 && (
                                                    <div className="flex flex-col gap-2">
                                                        <span className={cn("text-xs font-semibold uppercase tracking-wide", muted)}>
                                                            Kompetansemål
                                                        </span>
                                                        <ul className="flex flex-col gap-2">
                                                            {ch.aims.map((aim, i) => (
                                                                <li key={i} className="border-l-2 border-stone-300 pl-3 text-sm dark:border-stone-700">
                                                                    «{aim}»
                                                                </li>
                                                            ))}
                                                        </ul>
                                                    </div>
                                                )}
                                            </div>
                                        )}
                                    </AccordionContent>
                                </AccordionItem>
                            );
                        })}
                    </Accordion>
                    {learner && <p className={cn("mt-2 text-sm", muted)}>Mestring = andel riktige av dine siste 10 sjekkede svar i temaet.</p>}
                </div>

                <aside className="flex flex-col gap-3 xl:gap-5">
                    <Card>
                        <h3 className="text-lg font-semibold">Eksamenstrening</h3>
                        <p className={cn("text-sm", muted)}>Blandede oppgaver fra temaene du har jobbet med, som på eksamen. Valgfri tidtaker.</p>
                        <div className="grid grid-cols-2 gap-3">
                            <Button asChild variant="secondary" className={cn(TAP, YELLOW)}>
                                <Link href={`/kurs/${course.id}/eksamen?del=1`}>Del 1</Link>
                            </Button>
                            <Button asChild variant="outline" className={TAP}>
                                <Link href={`/kurs/${course.id}/eksamen?del=2`}>Del 2</Link>
                            </Button>
                        </div>
                        <p className={cn("text-sm", muted)}>Del 1 uten hjelpemidler. Del 2 regnes for hånd fra våren 2027.</p>
                    </Card>
                    {session.ready && (learner ? data && <RepeatList items={data.repeat} /> : <Gate what="lagre fremgang" />)}
                </aside>
            </div>
        </>
    );
}

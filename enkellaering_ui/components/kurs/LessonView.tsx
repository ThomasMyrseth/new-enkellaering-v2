"use client";

import { useEffect, useMemo, useState } from "react";
import { PlayCircle, Video } from "lucide-react";

import { Button } from "@/components/ui/button";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Markdown } from "@/components/pensum/Markdown";
import { bulletItems } from "@/components/pensum/ChapterOverview";
import { McPanel } from "@/components/kurs/McPanel";
import { TaskPanel } from "@/components/kurs/TaskPanel";
import { Card, Crumbs, Dots, ErrorCard, Gate, TAP, YELLOW, muted, useKursSession } from "@/components/kurs/ui";
import { embedUrl, kursApi, kursErrorText, parseYoutube, shortName } from "@/lib/kurs";
import { cn } from "@/lib/utils";
import type { KursLesson } from "@/types/kurs";
import type { RuleItem } from "@/types/pensum";

export type LessonVideo = { ruleId: string; label: string; id: string; start: number };

type Props = {
    subject: { id: string; name: string };
    chapter: { id: string; title: string };
    topic: { id: string; title: string; rules: RuleItem[]; rules_md: string };
};

const TAB = cn(
    "min-h-11 shrink-0 rounded-none border-b-[3px] border-transparent px-3.5 text-[15px] text-stone-600 dark:text-stone-400 xl:px-5 xl:text-base",
    "data-[state=active]:border-yellow-600 data-[state=active]:bg-transparent data-[state=active]:font-semibold data-[state=active]:shadow-none",
    "dark:data-[state=active]:bg-transparent",
);

function Count({ children }: { children: React.ReactNode }) {
    return <span className="ml-1.5 rounded-full bg-stone-200 px-1.5 text-xs font-normal text-stone-700 dark:bg-stone-800 dark:text-stone-300">{children}</span>;
}

export function LessonView({ subject, chapter, topic }: Props) {
    const session = useKursSession();
    const videos = useMemo(
        () =>
            topic.rules.flatMap((r) => {
                const y = r.video_url ? parseYoutube(r.video_url) : null;
                return y ? [{ ruleId: r.id, label: r.label, ...y }] : [];
            }),
        [topic.rules],
    );
    const [tab, setTab] = useState(videos.length ? "video" : "regler");
    const [vid, setVid] = useState(0);
    const [lesson, setLesson] = useState<KursLesson | null>(null);
    const [error, setError] = useState<string | null>(null);
    const [mcDone, setMcDone] = useState(0);
    const [tasksDone, setTasksDone] = useState(0);

    const load = () => {
        setError(null);
        kursApi.lesson(subject.id, chapter.id, topic.id).then(setLesson, (e) => setError(kursErrorText(e)));
    };
    useEffect(() => {
        if (session.learner) load();
        // eslint-disable-next-line react-hooks/exhaustive-deps
    }, [session.learner]);

    const showVideo = (ruleId: string) => {
        const i = videos.findIndex((v) => v.ruleId === ruleId);
        if (i < 0) return;
        setVid(i);
        setTab("video");
        window.scrollTo({ top: 0, behavior: "smooth" });
    };
    const videoFor = (ruleIds: string[]) => videos.find((v) => ruleIds.includes(v.ruleId));
    const partCount = lesson?.tasks.reduce((n, t) => n + t.parts.length, 0) ?? 0;

    const practice = (what: string, body: (l: KursLesson) => React.ReactNode) =>
        !session.ready ? null : !session.learner ? (
            <Gate what={what} />
        ) : error ? (
            <ErrorCard text={error} onRetry={load} />
        ) : !lesson ? (
            <p className={muted}>Henter …</p>
        ) : (
            body(lesson)
        );

    return (
        <div className="mx-auto flex w-full max-w-[1100px] flex-col gap-2">
            <Crumbs
                items={[
                    { label: "Kurs", href: "/kurs" },
                    { label: shortName(subject.name), href: `/kurs/${subject.id}` },
                    { label: chapter.title, href: `/kurs/${subject.id}` },
                ]}
            />
            <div className="flex flex-wrap items-end justify-between gap-3">
                <h1 className="text-[clamp(26px,5vw,40px)] font-semibold tracking-tight">{topic.title}</h1>
                {lesson?.mastery != null && (
                    <span className="flex items-center gap-2 text-sm">
                        <Dots pct={lesson.mastery} /> <span className={muted}>mestring {lesson.mastery} %</span>
                    </span>
                )}
            </div>

            <Tabs value={tab} onValueChange={setTab}>
                <TabsList
                    aria-label="Deler av leksjonen"
                    className="my-4 flex h-auto w-full justify-start gap-1 overflow-x-auto rounded-none border-b border-stone-300 bg-transparent p-0 dark:border-stone-700 dark:bg-transparent xl:my-7"
                >
                    {videos.length > 0 && (
                        <TabsTrigger value="video" className={TAB}>
                            Video<Count>{videos.length}</Count>
                        </TabsTrigger>
                    )}
                    <TabsTrigger value="regler" className={TAB}>
                        Regler<Count>{topic.rules.length}</Count>
                    </TabsTrigger>
                    <TabsTrigger value="flervalg" className={TAB}>
                        Flervalg{lesson && <Count>{`${mcDone}/${lesson.mc.length}`}</Count>}
                    </TabsTrigger>
                    <TabsTrigger value="oppgaver" className={TAB}>
                        Oppgaver{lesson && <Count>{`${tasksDone}/${partCount}`}</Count>}
                    </TabsTrigger>
                </TabsList>

                {videos.length > 0 && (
                    <TabsContent value="video" className="mt-0">
                        <VideoPanel videos={videos} index={vid} onPick={setVid} onQuiz={() => setTab("flervalg")} />
                    </TabsContent>
                )}
                <TabsContent value="regler" className="mt-0">
                    <RulesPanel rulesMd={topic.rules_md} rules={topic.rules} hasVideo={(id) => videos.some((v) => v.ruleId === id)} onVideo={showVideo} />
                </TabsContent>
                {/* forceMount keeps answers and tries when the learner switches tabs */}
                <TabsContent value="flervalg" forceMount className="mt-0 data-[state=inactive]:hidden">
                    {practice("ta flervalg", (l) => (
                        <McPanel questions={l.mc} videoFor={videoFor} onVideo={showVideo} onAnswered={setMcDone} onDone={() => setTab("oppgaver")} />
                    ))}
                </TabsContent>
                <TabsContent value="oppgaver" forceMount className="mt-0 data-[state=inactive]:hidden">
                    {practice("regne oppgaver med sjekk", (l) => (
                        <TaskPanel tasks={l.tasks} rules={topic.rules} videoFor={videoFor} onVideo={showVideo} onCorrect={setTasksDone} />
                    ))}
                </TabsContent>
            </Tabs>
        </div>
    );
}

function VideoPanel({ videos, index, onPick, onQuiz }: { videos: LessonVideo[]; index: number; onPick: (i: number) => void; onQuiz: () => void }) {
    const v = videos[index] ?? videos[0];
    return (
        <div className="flex flex-col gap-3 xl:gap-5">
            {videos.length > 1 && (
                <div role="group" aria-label="Videoer" className="flex flex-wrap gap-2">
                    {videos.map((x, i) => (
                        <button
                            key={x.ruleId}
                            type="button"
                            aria-pressed={i === index}
                            onClick={() => onPick(i)}
                            className={cn(
                                "inline-flex min-h-11 items-center gap-1.5 rounded-full border px-3 text-sm",
                                i === index ? "border-yellow-600 bg-yellow-200 dark:bg-yellow-900/60" : "border-stone-300 bg-white dark:border-stone-700 dark:bg-stone-950",
                            )}
                        >
                            <Video className="size-4" aria-hidden /> {x.label}
                        </button>
                    ))}
                </div>
            )}
            <div className="aspect-video overflow-hidden rounded-xl bg-stone-900">
                <iframe
                    key={`${v.id}-${v.start}`}
                    src={embedUrl(v.id, v.start)}
                    title={`Video: ${v.label}`}
                    className="size-full"
                    allow="accelerometer; encrypted-media; gyroscope; picture-in-picture"
                    allowFullScreen
                    loading="lazy"
                />
            </div>
            <p className={cn("text-sm", muted)}>Én video per regel.</p>
            <div>
                <Button variant="secondary" className={cn(TAP, YELLOW)} onClick={onQuiz}>
                    Test deg selv: Flervalg
                </Button>
            </div>
        </div>
    );
}

function RulesPanel({ rulesMd, rules, hasVideo, onVideo }: { rulesMd: string; rules: RuleItem[]; hasVideo: (id: string) => boolean; onVideo: (id: string) => void }) {
    // bulletItems and the backend's parse_rules both split on top-level "- " lines, so item i is rules[i].
    const items = bulletItems(rulesMd);
    if (!items.length) return <Markdown>{rulesMd}</Markdown>;
    return (
        <div className="flex flex-col gap-3 xl:gap-5">
            {items.map((item, i) => {
                const rule = rules[i];
                return (
                    <Card key={i} className="gap-2.5 xl:gap-3.5">
                        <div className="flex flex-wrap items-start justify-between gap-2">
                            <Markdown className="min-w-0 flex-1 text-base font-medium">{item.head}</Markdown>
                            {rule && hasVideo(rule.id) && (
                                <Button variant="ghost" size="sm" className="h-11" onClick={() => onVideo(rule.id)}>
                                    <PlayCircle aria-hidden /> Video
                                </Button>
                            )}
                        </div>
                        {item.body.join("\n").trim() && <Markdown className="text-stone-700 dark:text-stone-300">{item.body.join("\n")}</Markdown>}
                    </Card>
                );
            })}
        </div>
    );
}

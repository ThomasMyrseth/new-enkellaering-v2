import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";

import { PublicCard, PublicShell } from "@/components/pensum/PublicShell";
import { TaskView } from "@/components/pensum/TaskView";
import { fetchTask, kbHref } from "@/lib/pensum";

type Params = Promise<{ fag: string; kapittel: string; tema: string; id: string }>;

export async function generateMetadata({ params }: { params: Params }): Promise<Metadata> {
    const { fag, kapittel, tema, id } = await params;
    const data = await fetchTask(fag, kapittel, tema, id);
    if (!data) return { title: "Pensumhjelp | Enkel Læring" };
    const src = data.task.source ? ` Bygger på ${data.task.source.exam}, del ${data.task.source.part}, oppgave ${data.task.source.task}.` : "";
    return {
        title: `${data.task.title} – ${data.subject.name} ${data.chapter.title} | Pensumhjelp`,
        description: `Oppgave med hint og løsning i ${data.subject.name}, ${data.chapter.title.toLowerCase()}.${src}`,
    };
}

export default async function TaskPage({ params }: { params: Params }) {
    const { fag, kapittel, tema, id } = await params;
    const data = await fetchTask(fag, kapittel, tema, id);
    if (!data) notFound();
    const { subject, chapter, topic, task } = data;
    const exam = task.siblings.filter((t) => t.kind === "eksamen");
    return (
        <PublicShell
            crumbs={[
                { label: "Pensumhjelp", href: "/pensum" },
                { label: subject.name, href: "/pensum" },
                { label: chapter.title, href: `/pensum/${subject.id}/${chapter.id}` },
                { label: topic.title, href: `/pensum/${subject.id}/${chapter.id}/${topic.id}` },
                { label: task.title },
            ]}
        >
            <PublicCard>
                <TaskView data={data} />
            </PublicCard>
            {exam.length > 0 && (
                <div className="flex flex-col gap-2">
                    <span className="text-xs font-semibold uppercase tracking-wide text-stone-600 dark:text-stone-400">
                        Flere eksamensoppgaver i {chapter.title}
                    </span>
                    {exam.map((t) => (
                        <Link
                            key={t.ref}
                            href={kbHref(t.ref)}
                            className="flex flex-wrap items-center justify-between gap-2 rounded-lg border border-stone-200 bg-white p-4 hover:bg-stone-50 dark:border-stone-800 dark:bg-stone-950 dark:hover:bg-stone-900"
                        >
                            <span className="flex flex-col gap-0.5">
                                <span className="font-semibold">{t.title}</span>
                                {t.source && (
                                    <span className="text-sm text-stone-600 dark:text-stone-400">
                                        Bygger på {t.source.exam} · Del {t.source.part} · Oppgave {t.source.task}
                                    </span>
                                )}
                            </span>
                            <span className="text-sm text-amber-800 dark:text-amber-300">Åpne →</span>
                        </Link>
                    ))}
                </div>
            )}
        </PublicShell>
    );
}

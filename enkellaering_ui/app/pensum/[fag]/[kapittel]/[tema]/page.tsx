import type { Metadata } from "next";
import { notFound } from "next/navigation";

import { FigureCard, TopicSection } from "@/components/pensum/ChapterOverview";
import { PublicCard, PublicShell } from "@/components/pensum/PublicShell";
import { fetchTopic } from "@/lib/pensum";

type Params = Promise<{ fag: string; kapittel: string; tema: string }>;

export async function generateMetadata({ params }: { params: Params }): Promise<Metadata> {
    const { fag, kapittel, tema } = await params;
    const data = await fetchTopic(fag, kapittel, tema);
    if (!data) return { title: "Pensumhjelp | Enkel Læring" };
    return {
        title: `${data.topic.title} – ${data.subject.name} | Pensumhjelp`,
        description: `${data.topic.title} i ${data.subject.name}: regler, nøkkelpunkter og oppgaver med løsning.`,
    };
}

export default async function TopicPage({ params }: { params: Params }) {
    const { fag, kapittel, tema } = await params;
    const data = await fetchTopic(fag, kapittel, tema);
    if (!data) notFound();
    const { subject, chapter, topic } = data;
    return (
        <PublicShell
            crumbs={[
                { label: "Pensumhjelp", href: "/pensum" },
                { label: subject.name, href: "/pensum" },
                { label: chapter.title, href: `/pensum/${subject.id}/${chapter.id}` },
                { label: topic.title },
            ]}
        >
            <PublicCard>
                <div className="flex flex-col gap-6">
                    <div className="flex flex-col gap-1">
                        <span className="text-sm text-stone-600 dark:text-stone-400">
                            {subject.name} · {chapter.title}
                        </span>
                        <h1 className="text-3xl font-semibold tracking-tight">{topic.title}</h1>
                    </div>
                    <TopicSection topic={topic} headingAs="h2" />
                </div>
            </PublicCard>
            {chapter.figures.map((f) => (
                <FigureCard key={f.id} figure={f} />
            ))}
        </PublicShell>
    );
}

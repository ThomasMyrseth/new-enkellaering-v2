import type { Metadata } from "next";
import { notFound } from "next/navigation";

import { LessonView } from "@/components/kurs/LessonView";
import { KursShell } from "@/components/kurs/ui";
import { fetchTopic } from "@/lib/pensum";
import { SITE_URL } from "@/lib/kurs";

type Params = Promise<{ fag: string; kapittel: string; tema: string }>;

export async function generateMetadata({ params }: { params: Params }): Promise<Metadata> {
    const { fag, kapittel, tema } = await params;
    const data = await fetchTopic(fag, kapittel, tema);
    if (!data) return { title: "Kurs | Enkel Læring" };
    return {
        title: `${data.topic.title} – ${data.subject.name} | Enkel Læring Kurs`,
        description: `${data.topic.title} i ${data.subject.name}: video, regler, flervalg og oppgaver med svarsjekk. Gratis.`,
        // The rules are the same text as the Pensumhjelp topic page; point search engines there.
        alternates: { canonical: `${SITE_URL}/pensum/${fag}/${kapittel}/${tema}` },
    };
}

export default async function LessonPage({ params }: { params: Params }) {
    const { fag, kapittel, tema } = await params;
    const data = await fetchTopic(fag, kapittel, tema);
    if (!data) notFound();
    const { subject, chapter, topic } = data;
    return (
        <KursShell>
            <LessonView
                subject={{ id: subject.id, name: subject.name }}
                chapter={{ id: chapter.id, title: chapter.title }}
                topic={{ id: topic.id, title: topic.title, rules: topic.rules, rules_md: topic.rules_md, intro_md: topic.intro_md, key_points_md: topic.key_points_md }}
                figures={chapter.figures}
            />
        </KursShell>
    );
}

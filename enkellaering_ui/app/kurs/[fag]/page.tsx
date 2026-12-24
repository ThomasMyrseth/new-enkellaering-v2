import type { Metadata } from "next";
import { notFound } from "next/navigation";

import { CourseView, type CourseOutline } from "@/components/kurs/CourseView";
import { KursShell } from "@/components/kurs/ui";
import { fetchCatalog, fetchChapter } from "@/lib/pensum";
import { SITE_URL } from "@/lib/kurs";

type Params = Promise<{ fag: string }>;

async function outline(fag: string): Promise<CourseOutline | null> {
    const subject = (await fetchCatalog())?.stages.flatMap((g) => g.subjects).find((s) => s.id === fag);
    if (!subject) return null;
    // The chapter routes give each topic's rules, so the outline can show how many videos a topic has.
    const full = await Promise.all(subject.chapters.map((c) => fetchChapter(fag, c.id)));
    return {
        id: subject.id,
        name: subject.name,
        chapters: subject.chapters.map((c, i) => ({
            id: c.id,
            title: c.title,
            intro_md: full[i]?.chapter.intro_md ?? "",
            aims: full[i]?.chapter.aims ?? [],
            topics: c.topics.map((t) => ({
                id: t.id,
                title: t.title,
                videos: full[i]?.chapter.topics.find((x) => x.id === t.id)?.rules.filter((r) => r.video_url).length ?? 0,
            })),
        })),
    };
}

export async function generateMetadata({ params }: { params: Params }): Promise<Metadata> {
    const { fag } = await params;
    const subject = (await fetchCatalog())?.stages.flatMap((g) => g.subjects).find((s) => s.id === fag);
    if (!subject) return { title: "Kurs | Enkel Læring" };
    return {
        title: `${subject.name} – gratis kurs med video og oppgaver | Enkel Læring Kurs`,
        description: `Gratis kurs i ${subject.name}: korte videoer, flervalg og oppgaver med svarsjekk for hvert tema, og eksamenstrening.`,
        alternates: { canonical: `${SITE_URL}/kurs/${subject.id}` },
    };
}

export default async function CoursePage({ params }: { params: Params }) {
    const { fag } = await params;
    const data = await outline(fag);
    if (!data) notFound();
    return (
        <KursShell>
            <CourseView course={data} />
        </KursShell>
    );
}

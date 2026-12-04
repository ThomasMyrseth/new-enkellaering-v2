import type { Metadata } from "next";
import { notFound } from "next/navigation";

import { PublicChapterView } from "@/components/pensum/PublicChapterView";
import { PublicShell } from "@/components/pensum/PublicShell";
import { fetchChapter } from "@/lib/pensum";

type Params = Promise<{ fag: string; kapittel: string }>;

export async function generateMetadata({ params }: { params: Params }): Promise<Metadata> {
    const { fag, kapittel } = await params;
    const data = await fetchChapter(fag, kapittel);
    if (!data) return { title: "Pensumhjelp | Enkel Læring" };
    return {
        title: `${data.chapter.title} – ${data.subject.name} | Pensumhjelp`,
        description: `Hva er pensum i ${data.chapter.title.toLowerCase()} i ${data.subject.name}? Regler, nøkkelpunkter, eksamensoppgaver og øvingsoppgaver med løsning.`,
    };
}

export default async function ChapterPage({ params }: { params: Params }) {
    const { fag, kapittel } = await params;
    const data = await fetchChapter(fag, kapittel);
    if (!data) notFound();
    return (
        <PublicShell wide crumbs={[{ label: "Pensumhjelp", href: "/pensum" }, { label: data.subject.name, href: "/pensum" }, { label: data.chapter.title }]}>
            <PublicChapterView data={data} />
        </PublicShell>
    );
}

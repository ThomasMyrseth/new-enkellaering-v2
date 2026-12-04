import type { Metadata } from "next";
import { notFound } from "next/navigation";

import { FigureCard } from "@/components/pensum/ChapterOverview";
import { PublicShell } from "@/components/pensum/PublicShell";
import { fetchChapter } from "@/lib/pensum";

type Params = Promise<{ fag: string; kapittel: string; figur: string }>;

async function load(params: Params) {
    const { fag, kapittel, figur } = await params;
    const data = await fetchChapter(fag, kapittel);
    const figure = data?.chapter.figures.find((f) => f.id === figur);
    return data && figure ? { data, figure } : null;
}

export async function generateMetadata({ params }: { params: Params }): Promise<Metadata> {
    const found = await load(params);
    if (!found) return { title: "Pensumhjelp | Enkel Læring" };
    return {
        title: `${found.figure.title} – ${found.data.subject.name} | Pensumhjelp`,
        description: `Interaktiv figur: ${found.figure.title} (${found.data.subject.name}, ${found.data.chapter.title.toLowerCase()}).`,
    };
}

export default async function FigurePage({ params }: { params: Params }) {
    const found = await load(params);
    if (!found) notFound();
    const { data, figure } = found;
    return (
        <PublicShell
            crumbs={[
                { label: "Pensumhjelp", href: "/pensum" },
                { label: data.subject.name, href: "/pensum" },
                { label: data.chapter.title, href: `/pensum/${data.subject.id}/${data.chapter.id}` },
                { label: figure.title },
            ]}
        >
            <FigureCard figure={figure} standalone />
        </PublicShell>
    );
}

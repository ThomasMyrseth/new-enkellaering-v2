import type { Metadata } from "next";
import { notFound } from "next/navigation";

import { ExamView } from "@/components/kurs/ExamView";
import { KursShell } from "@/components/kurs/ui";
import { fetchCatalog } from "@/lib/pensum";

type Params = Promise<{ fag: string }>;
type Search = Promise<{ del?: string }>;

export const metadata: Metadata = { title: "Eksamenstrening | Enkel Læring Kurs", robots: { index: false } };

export default async function ExamPage({ params, searchParams }: { params: Params; searchParams: Search }) {
    const { fag } = await params;
    const { del } = await searchParams;
    const subject = (await fetchCatalog())?.stages.flatMap((g) => g.subjects).find((s) => s.id === fag);
    if (!subject) notFound();
    const topics = subject.chapters.flatMap((c) => c.topics.map((t) => ({ ref: `${fag}/${c.id}/${t.id}`, title: t.title })));
    return (
        <KursShell>
            <ExamView subject={{ id: subject.id, name: subject.name }} part={del === "2" ? "2" : "1"} topics={topics} />
        </KursShell>
    );
}

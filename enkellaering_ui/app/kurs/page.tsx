import type { Metadata } from "next";
import { ListChecks, PenLine, Video } from "lucide-react";

import { KursLanding } from "@/components/kurs/KursLanding";
import { Card, KursShell } from "@/components/kurs/ui";
import { fetchCatalog } from "@/lib/pensum";
import { shortName, stageLabel } from "@/lib/kurs";

export const metadata: Metadata = {
    title: "Gratis kurs i matematikk – video, flervalg og oppgaver | Enkel Læring Kurs",
    description:
        "Gratis mattekurs fra 7. trinn til R2: korte videoer, flervalg med forklaring og oppgaver der svaret sjekkes med en gang. Fremgangen lagres.",
};

const FEATURES = [
    { Icon: Video, title: "Video", text: "Korte forklaringer per regel, med kapitler du kan hoppe mellom." },
    { Icon: ListChecks, title: "Flervalg", text: "Ett spørsmål om gangen, med forklaring på hvorfor et svar er feil." },
    { Icon: PenLine, title: "Oppgaver med sjekk", text: "Skriv svaret, få det sjekket, og se løsningsforslaget etterpå." },
];

export default async function KursPage() {
    const catalog = await fetchCatalog();
    const subjects =
        catalog?.stages.flatMap((g) => g.subjects.map((s) => ({ id: s.id, name: shortName(s.name), level: stageLabel(s.stage) }))) ?? [];
    return (
        <KursShell>
            <KursLanding subjects={subjects}>
                <section aria-label="Hva du får" className="grid gap-3 md:grid-cols-3 xl:mb-8 xl:gap-6">
                    {FEATURES.map(({ Icon, title, text }) => (
                        <Card key={title} className="flex-row items-start">
                            <Icon className="size-7 shrink-0 text-amber-800 dark:text-amber-300" aria-hidden />
                            <div className="flex flex-col gap-1">
                                <h2 className="text-lg font-semibold">{title}</h2>
                                <p className="text-sm text-stone-600 dark:text-stone-400">{text}</p>
                            </div>
                        </Card>
                    ))}
                </section>
            </KursLanding>
        </KursShell>
    );
}

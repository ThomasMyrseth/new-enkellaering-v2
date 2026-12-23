import type { Metadata } from "next";

import { LearnerMinSide } from "@/components/kurs/LearnerMinSide";
import { KursShell } from "@/components/kurs/ui";
import { fetchCatalog } from "@/lib/pensum";
import { shortName } from "@/lib/kurs";

export const metadata: Metadata = { title: "Min side | Enkel Læring Kurs", robots: { index: false } };

export default async function KursMinSidePage() {
    const catalog = await fetchCatalog();
    const subjects = catalog?.stages.flatMap((g) => g.subjects.map((s) => ({ id: s.id, name: shortName(s.name) }))) ?? [];
    return (
        <KursShell>
            <LearnerMinSide subjects={subjects} />
        </KursShell>
    );
}

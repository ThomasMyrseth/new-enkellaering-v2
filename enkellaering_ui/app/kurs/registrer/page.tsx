import type { Metadata } from "next";

import { SignupForm } from "@/components/kurs/SignupForm";
import { KursShell } from "@/components/kurs/ui";
import { fetchCatalog } from "@/lib/pensum";
import { shortName } from "@/lib/kurs";

export const metadata: Metadata = {
    title: "Lag gratis konto | Enkel Læring Kurs",
    description: "Lag en gratis konto i Enkel Læring Kurs: video, flervalg og oppgaver med sjekk, og fremgangen din lagres.",
};

export default async function RegistrerPage() {
    const catalog = await fetchCatalog();
    const subjects = catalog?.stages.flatMap((g) => g.subjects.map((s) => ({ id: s.id, name: shortName(s.name) }))) ?? [];
    return (
        <KursShell narrow>
            <SignupForm subjects={subjects} />
        </KursShell>
    );
}

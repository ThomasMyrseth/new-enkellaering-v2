import type { Metadata } from "next";
import Link from "next/link";

import { PublicCard, PublicShell, UnavailableNotice } from "@/components/pensum/PublicShell";
import { fetchCatalog } from "@/lib/pensum";

export const metadata: Metadata = {
    title: "Pensumhjelp – matematikk fra 7. trinn til VG3 | Enkel Læring",
    description:
        "Hva er pensum i matte? Regler, nøkkelpunkter, eksamensoppgaver og øving for hvert kapittel, fra 7. trinn til S2 og R2. Bygger på LK20 og tidligere eksamener.",
};

export default async function PensumIndexPage() {
    const catalog = await fetchCatalog();
    return (
        <PublicShell crumbs={[{ label: "Pensumhjelp" }]}>
            <PublicCard>
                <div className="flex flex-col gap-2">
                    <h1 className="text-3xl font-semibold tracking-tight">Pensumhjelp</h1>
                    <p className="max-w-2xl text-stone-700 dark:text-stone-300">
                        Velg fag og kapittel, så ser du hva som er pensum: regler, nøkkelpunkter, eksamensoppgaver og øving. Alt bygger på
                        læreplanen (LK20) og tidligere eksamener.
                    </p>
                </div>
            </PublicCard>
            {!catalog && <UnavailableNotice />}
            {catalog?.stages.map((group) => (
                <PublicCard key={group.stage}>
                    <h2 className="mb-4 text-xl font-semibold">{group.stage}</h2>
                    <div className="grid gap-6 sm:grid-cols-2">
                        {group.subjects.map((s) => (
                            <div key={s.id} className="flex flex-col gap-2">
                                <h3 className="font-semibold">{s.name}</h3>
                                <ul className="flex flex-col gap-1">
                                    {s.chapters.map((c) => (
                                        <li key={c.id}>
                                            <Link
                                                href={`/pensum/${s.id}/${c.id}`}
                                                className="inline-flex items-center text-amber-800 underline-offset-2 hover:underline dark:text-amber-300 max-lg:min-h-10"
                                            >
                                                {c.title}
                                            </Link>
                                        </li>
                                    ))}
                                </ul>
                            </div>
                        ))}
                    </div>
                </PublicCard>
            ))}
        </PublicShell>
    );
}
